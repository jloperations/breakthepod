set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
docker exec btp-worker crictl pull localhost:5001/lab/crictl-demo:1
