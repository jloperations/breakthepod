set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
docker pull -q alpine:3.21 >/dev/null
for t in v1 stable; do docker tag alpine:3.21 localhost:5001/lab/tools:$t; docker push -q localhost:5001/lab/tools:$t >/dev/null; done
