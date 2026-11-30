set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
docker pull -q busybox:1.37 >/dev/null
docker tag busybox:1.37 localhost:5001/lab/crictl-demo:1
docker push -q localhost:5001/lab/crictl-demo:1 >/dev/null
docker exec btp-worker crictl rmi localhost:5001/lab/crictl-demo:1 >/dev/null 2>&1 || true
