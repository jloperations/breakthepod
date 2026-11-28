#!/usr/bin/env bash
# Instala metrics-server (idempotente).
set -euo pipefail
cd "$(dirname "$0")/.."
[ "${1:-}" = metrics-server ] || { echo "uso: $0 metrics-server"; exit 1; }
helm repo add metrics-server https://kubernetes-sigs.github.io/metrics-server/ >/dev/null 2>&1 || true
helm repo update >/dev/null
helm upgrade --install metrics-server metrics-server/metrics-server --version 3.14.0 -n kube-system \
  -f platform/metrics-server/values.yaml --wait --timeout 5m
