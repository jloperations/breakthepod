set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0003
docker pull -q busybox:1.37 >/dev/null
docker tag busybox:1.37 localhost:5001/lab/app:1
docker push localhost:5001/lab/app:1 2>&1 | awk '/digest:/ {print $3}' > $WORK/digest
