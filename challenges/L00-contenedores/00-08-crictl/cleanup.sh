K="kubectl --context $KUBECONFIG_CONTEXT"
docker exec btp-worker crictl rmi localhost:5001/lab/crictl-demo:1 >/dev/null 2>&1 || true
