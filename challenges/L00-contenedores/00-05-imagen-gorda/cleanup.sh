K="kubectl --context $KUBECONFIG_CONTEXT"
docker rmi -f localhost:5001/lab/bloated:1 >/dev/null 2>&1 || true
