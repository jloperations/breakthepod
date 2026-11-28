set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
docker rm -f lab00-web lab00-probe >/dev/null 2>&1 || true
docker run -d --name lab00-web nginx:1.27-alpine >/dev/null
