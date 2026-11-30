#!/usr/bin/env bash
# Levanta el laboratorio. Idempotente.
set -euo pipefail
cd "$(dirname "$0")/.."
NAME=btp; REG=btp-registry; PORT=5001
CILIUM=1.20.5; METALLB=0.16.2

docker info >/dev/null 2>&1 || { echo "Docker no está en marcha (Mac: open -a OrbStack · Linux/WSL: sudo systemctl start docker)"; exit 1; }

# La versión anterior (otro nombre) usa el mismo puerto 5001: hay que quitarla antes
OLD="k8""slab"
if kind get clusters 2>/dev/null | grep -qx "$OLD" || docker inspect "$OLD-registry" >/dev/null 2>&1; then
  echo "✘ Queda el clúster de la versión anterior. Bórralo (tu progreso se conserva) y repite:" >&2
  echo "    kind delete cluster --name $OLD; docker rm -f $OLD-registry" >&2
  exit 1
fi

# Registry local
if ! docker inspect "$REG" >/dev/null 2>&1; then
  docker run -d --restart=always -p "127.0.0.1:${PORT}:5000" --name "$REG" registry:2 >/dev/null
fi

# Clúster
if ! kind get clusters 2>/dev/null | grep -qx "$NAME"; then
  kind create cluster --config cluster/kind.yaml --wait 0s
fi
kubectl config use-context "kind-$NAME" >/dev/null

# Registry <-> kind
docker network connect kind "$REG" 2>/dev/null || true
for n in $(kind get nodes --name "$NAME"); do
  docker exec "$n" mkdir -p "/etc/containerd/certs.d/localhost:${PORT}"
  printf 'server = "http://%s:5000"\n[host."http://%s:5000"]\n' "$REG" "$REG" |
    docker exec -i "$n" tee "/etc/containerd/certs.d/localhost:${PORT}/hosts.toml" >/dev/null
done

# Gateway API CRDs (antes de Cilium para que active el controlador)
kubectl apply --server-side --force-conflicts -f https://github.com/kubernetes-sigs/gateway-api/releases/download/v1.5.1/standard-install.yaml >/dev/null

# Cilium
helm repo add cilium https://helm.cilium.io >/dev/null 2>&1 || true
helm repo add metallb https://metallb.github.io/metallb >/dev/null 2>&1 || true
helm repo update >/dev/null
helm upgrade --install cilium cilium/cilium --version "$CILIUM" -n kube-system \
  -f cluster/cilium-values.yaml --wait --timeout 10m
kubectl wait --for=condition=Ready nodes --all --timeout=300s

# MetalLB (pool dentro de la red docker de kind)
helm upgrade --install metallb metallb/metallb --version "$METALLB" \
  -n metallb-system --create-namespace --wait --timeout 10m
SUBNET=$(docker network inspect kind -f '{{range .IPAM.Config}}{{println .Subnet}}{{end}}' | grep -E '^[0-9]+\.' | head -1)
PREFIX=$(echo "$SUBNET" | awk -F. '{print $1"."$2}')
kubectl apply -f - <<YAML
apiVersion: metallb.io/v1beta1
kind: IPAddressPool
metadata: {name: lab-pool, namespace: metallb-system}
spec: {addresses: ["${PREFIX}.255.200-${PREFIX}.255.250"]}
---
apiVersion: metallb.io/v1beta1
kind: L2Advertisement
metadata: {name: lab-l2, namespace: metallb-system}
YAML
./scripts/platform.sh metrics-server >/dev/null
echo "✔ Laboratorio listo (contexto kind-$NAME, registry localhost:${PORT})"
