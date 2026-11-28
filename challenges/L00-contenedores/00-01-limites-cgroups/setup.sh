set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
docker rm -f lab00-limits >/dev/null 2>&1 || true
