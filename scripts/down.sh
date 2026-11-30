#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
if ! docker info >/dev/null 2>&1; then
  echo "✘ Docker no responde. Arráncalo (OrbStack, o Docker en Linux/WSL) y repite 'make down'." >&2
  exit 1
fi
kind delete cluster --name k8slab
docker rm -f k8slab-registry >/dev/null 2>&1 || true
echo "✔ Laboratorio destruido (el progreso en ~/.k8slab se conserva)"
