#!/usr/bin/env bash
# Prepara un Mac (o Ubuntu/WSL2) para k8slab. Idempotente.
#   ./install.sh --check        solo diagnostica, no cambia nada
#   ./install.sh                instala dependencias y levanta el clúster
#   ./install.sh --no-cluster   instala dependencias sin levantar el clúster
set -euo pipefail
cd "$(dirname "$0")"
MODE=${1:-all}
case "$MODE" in all|--check|--no-cluster) ;; *) echo "uso: $0 [--check|--no-cluster]"; exit 1 ;; esac

ok()   { printf '✔ %s\n' "$*"; }
warn() { printf '⚠ %s\n' "$*"; }
die()  { printf '✘ %s\n' "$*" >&2; exit 1; }

# --- equipo
[ "$(uname -s)" != Linux ] || exec ./scripts/install-linux.sh "$MODE"
[ "$(uname -s)" = Darwin ] || die "macOS o Linux. En Windows, usa install.ps1."
if [ "$(sysctl -n hw.optional.arm64 2>/dev/null || echo 0)" = 1 ]; then   # fiable también bajo Rosetta
  ARCH=arm64; BREW=/opt/homebrew/bin/brew
else
  ARCH=x86_64; BREW=/usr/local/bin/brew
fi
RAM=$(( $(sysctl -n hw.memsize) / 1073741824 ))
DISK=$(df -g "$HOME" | awk 'NR==2 {print $4}')
echo "Equipo: $(sysctl -n machdep.cpu.brand_string) · $ARCH · ${RAM} GB RAM · ${DISK} GB libres · macOS $(sw_vers -productVersion)"
[ "$ARCH" = arm64 ] || warn "Mac Intel: no probado."
[ "$RAM" -ge 8 ]  || die "Hacen falta al menos 8 GB de RAM (el lab levanta 4 nodos)."
[ "$RAM" -ge 16 ] || warn "Con menos de 16 GB irá justo: cierra aplicaciones pesadas."
[ "$DISK" -ge 20 ] || warn "Poco disco libre (recomendado: 20 GB o más)."

export PATH="$PATH:$HOME/.orbstack/bin"
[ -x "$BREW" ] || BREW=$(command -v brew || true)

if [ "$MODE" = --check ]; then
  [ -n "$BREW" ] && ok "Homebrew" || warn "falta Homebrew"
  [ -d /Applications/OrbStack.app ] && ok "OrbStack" || warn "falta OrbStack"
  for c in docker kind kubectl helm cilium kubeseal python3; do
    command -v "$c" >/dev/null && ok "$c" || warn "falta $c"
  done
  docker info >/dev/null 2>&1 && ok "Docker responde" || warn "Docker no responde"
  exit 0
fi

# --- Homebrew
if [ -z "$BREW" ]; then
  read -r -p "Falta Homebrew. ¿Ejecutar su instalador oficial (brew.sh)? [s/N] " a
  [ "$a" = s ] || die "Instálalo desde https://brew.sh y repite."
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
  [ "$ARCH" = arm64 ] && BREW=/opt/homebrew/bin/brew || BREW=/usr/local/bin/brew
fi
eval "$("$BREW" shellenv)"

# --- herramientas
[ -d /Applications/OrbStack.app ] || "$BREW" install --cask orbstack
"$BREW" bundle --file Brewfile --no-upgrade

# --- OrbStack en marcha
if ! docker info >/dev/null 2>&1; then
  open -a OrbStack
  echo "Esperando a OrbStack (la primera vez, completa su asistente)..."
  for _ in $(seq 60); do docker info >/dev/null 2>&1 && break; sleep 3; done
  docker info >/dev/null 2>&1 || die "Docker no responde. Abre OrbStack y repite."
fi
CTX=$(docker context show)
[ "$CTX" = orbstack ] || warn "docker usa el contexto '$CTX', no 'orbstack' (docker context use orbstack)."
VM=$(( $(docker info --format '{{.MemTotal}}') / 1073741824 ))
[ "$VM" -ge 5 ] || warn "Docker solo tiene ${VM} GB. Súbelo en OrbStack > Settings."
if ! docker inspect k8slab-registry >/dev/null 2>&1 && lsof -nP -iTCP:5001 -sTCP:LISTEN >/dev/null 2>&1; then
  die "El puerto 5001 está ocupado; libéralo y repite."
fi

# --- CLI
PY="$("$BREW" --prefix)/bin/python3"
[ -x .venv/bin/python ] || "$PY" -m venv .venv
.venv/bin/pip install -q -e .
ok "CLI k8slab instalada"

[ "$MODE" = --no-cluster ] || ./scripts/up.sh

printf '\nListo. En cada terminal nueva:\n  source %s/.venv/bin/activate\n  k8slab list\n' "$PWD"
