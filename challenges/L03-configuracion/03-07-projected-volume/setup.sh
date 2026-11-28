set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0307
$K create cm cfg -n c0307 --from-literal=a=1
$K create secret generic sec -n c0307 --from-literal=b=2
