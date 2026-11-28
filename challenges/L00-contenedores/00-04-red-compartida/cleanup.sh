K="kubectl --context $KUBECONFIG_CONTEXT"
docker rm -f lab00-web lab00-probe >/dev/null 2>&1 || true
