K="kubectl --context $KUBECONFIG_CONTEXT"
docker rmi -f localhost:5001/lab/hello:1 >/dev/null 2>&1 || true
