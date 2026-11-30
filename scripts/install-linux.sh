#!/usr/bin/env bash
# Prepara Ubuntu (WSL2 en Windows) para k8slab. Idempotente. Lo llama ./install.sh
set -euo pipefail
cd "$(dirname "$0")/.."
MODE=${1:-all}

KIND=v0.33.0; KUBECTL=v1.35.2; HELM=v4.1.4; KUBESEAL=0.41.2

ok()   { printf '✔ %s\n' "$*"; }
warn() { printf '⚠ %s\n' "$*"; }
die()  { printf '✘ %s\n' "$*" >&2; exit 1; }

# --- equipo
case "$(uname -m)" in x86_64) ARCH=amd64 ;; aarch64|arm64) ARCH=arm64 ;; *) die "Arquitectura no soportada: $(uname -m)" ;; esac
command -v apt-get >/dev/null || die "Solo Ubuntu/Debian (en Windows, usa install.ps1)."
WSL=0
if grep -qi microsoft /proc/sys/kernel/osrelease; then
  WSL=1
  grep -qi wsl2 /proc/sys/kernel/osrelease || die "Esto es WSL 1. En PowerShell: wsl --set-version <distro> 2"
fi
case "$PWD" in /mnt/*) die "Clona el repo dentro de Linux (cd ~), no en $PWD: en /mnt/ va muy lento y fallan los permisos." ;; esac
RAM=$(awk '/MemTotal/ {printf "%d", $2/1048576}' /proc/meminfo)
DISK=$(df -BG --output=avail "$HOME" | tail -1 | tr -dc 0-9)
echo "Equipo: $ARCH · ${RAM} GB RAM · ${DISK} GB libres · $(. /etc/os-release; echo "$PRETTY_NAME")$([ $WSL = 1 ] && echo ' (WSL2)')"
MEMHINT="En Windows, crea %UserProfile%\\.wslconfig con las líneas [wsl2] y memory=8GB, y ejecuta: wsl --shutdown"
[ "$RAM" -ge 4 ] || die "Hacen falta al menos 5 GB de RAM para el lab. $([ $WSL = 1 ] && echo "$MEMHINT")"
[ "$RAM" -ge 6 ] || warn "Poca RAM, irá justo. $([ $WSL = 1 ] && echo "$MEMHINT")"
[ "$DISK" -ge 20 ] || warn "Poco disco libre (recomendado: 20 GB o más)."

if [ "$MODE" = --check ]; then
  for c in docker kind kubectl helm kubeseal python3 curl make; do
    command -v "$c" >/dev/null && ok "$c" || warn "falta $c"
  done
  docker info >/dev/null 2>&1 && ok "Docker responde" || warn "Docker no responde"
  exit 0
fi

SUDO=sudo; [ "$(id -u)" = 0 ] && SUDO=

# --- paquetes del sistema
PKGS="ca-certificates curl git make iproute2 python3 python3-venv"
command -v docker >/dev/null || PKGS="$PKGS docker.io docker-buildx"   # si ya hay Docker (p. ej. Docker Desktop), se respeta
$SUDO apt-get update -qq
$SUDO env DEBIAN_FRONTEND=noninteractive apt-get install -y -qq $PKGS >/dev/null
python3 -c 'import sys; sys.exit(sys.version_info < (3, 11))' || die "Hace falta Python 3.11 o superior (Ubuntu 24.04 lo trae)."
ok "paquetes del sistema"

# --- Docker en marcha y accesible sin sudo
if ! docker info >/dev/null 2>&1; then
  [ -d /run/systemd/system ] || die "systemd desactivado. Añade a /etc/wsl.conf las líneas [boot] y systemd=true, ejecuta 'wsl --shutdown' en Windows y repite."
  $SUDO systemctl enable --now docker >/dev/null 2>&1 || true
  if ! docker info >/dev/null 2>&1; then
    $SUDO docker info >/dev/null 2>&1 || die "Docker no arranca (si usas Docker Desktop, ábrelo y activa la integración WSL de esta distro)."
    [ -z "${K8SLAB_SG:-}" ] || die "Sigue sin haber permiso sobre Docker. Cierra la terminal, ábrela y repite."
    $SUDO usermod -aG docker "$(id -un)"
    warn "Te he añadido al grupo docker. En terminales ya abiertas: 'wsl --shutdown' (o cierra sesión)."
    exec sg docker -c "K8SLAB_SG=1 ./install.sh $MODE"
  fi
fi
ok "Docker responde"

# kind con 4 nodos agota los límites de inotify por defecto ("too many open files")
printf 'fs.inotify.max_user_watches=524288\nfs.inotify.max_user_instances=512\n' | $SUDO tee /etc/sysctl.d/99-k8slab.conf >/dev/null
$SUDO sysctl -q -p /etc/sysctl.d/99-k8slab.conf >/dev/null 2>&1 || warn "no pude subir los límites de inotify"

# --- herramientas (solo las que falten), con versión fija y checksum
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
fetch() { curl -fsSL --retry 3 "$1" -o "$2"; }
verify() { echo "$2  $1" | sha256sum -c --quiet - || die "checksum incorrecto: ${1##*/}"; }
put() { $SUDO install -m 0755 "$1" "/usr/local/bin/$2"; ok "$2 instalado"; }

if ! command -v kind >/dev/null; then
  u=https://github.com/kubernetes-sigs/kind/releases/download/$KIND/kind-linux-$ARCH
  fetch "$u" "$TMP/kind"; fetch "$u.sha256sum" "$TMP/sum"
  verify "$TMP/kind" "$(awk '{print $1}' "$TMP/sum")"; put "$TMP/kind" kind
fi
if ! command -v kubectl >/dev/null; then
  u=https://dl.k8s.io/release/$KUBECTL/bin/linux/$ARCH/kubectl
  fetch "$u" "$TMP/kubectl"; fetch "$u.sha256" "$TMP/sum"
  verify "$TMP/kubectl" "$(awk '{print $1}' "$TMP/sum")"; put "$TMP/kubectl" kubectl
fi
if ! command -v helm >/dev/null; then
  u=https://get.helm.sh/helm-$HELM-linux-$ARCH.tar.gz
  fetch "$u" "$TMP/helm.tgz"; fetch "$u.sha256sum" "$TMP/sum"
  verify "$TMP/helm.tgz" "$(awk '{print $1}' "$TMP/sum")"
  tar -xzf "$TMP/helm.tgz" -C "$TMP"; put "$TMP/linux-$ARCH/helm" helm
fi
if ! command -v kubeseal >/dev/null; then
  base=https://github.com/bitnami-labs/sealed-secrets/releases/download/v$KUBESEAL
  f=kubeseal-$KUBESEAL-linux-$ARCH.tar.gz
  fetch "$base/$f" "$TMP/$f"; fetch "$base/sealed-secrets_${KUBESEAL}_checksums.txt" "$TMP/sum"
  verify "$TMP/$f" "$(awk -v f="$f" '$2 == f {print $1}' "$TMP/sum")"
  tar -xzf "$TMP/$f" -C "$TMP" kubeseal; put "$TMP/kubeseal" kubeseal
fi

if ! docker inspect k8slab-registry >/dev/null 2>&1 && [ -n "$(ss -Hltn 'sport = :5001')" ]; then
  die "El puerto 5001 está ocupado; libéralo y repite."
fi

# --- CLI
[ -x .venv/bin/pip ] || { rm -rf .venv; python3 -m venv .venv; }
.venv/bin/pip install -q -e .
ok "CLI k8slab instalada"

[ "$MODE" = --no-cluster ] || ./scripts/up.sh

printf '\nListo. En cada terminal nueva:\n  source %s/.venv/bin/activate\n  k8slab list\n' "$PWD"
