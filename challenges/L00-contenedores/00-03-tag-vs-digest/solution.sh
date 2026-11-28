set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K run pinned -n c0003 --image=localhost:5001/lab/app@$(cat $WORK/digest) -- sleep 3600
$K wait pod/pinned -n c0003 --for=condition=Ready --timeout=90s
