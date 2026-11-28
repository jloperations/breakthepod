set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0403
