set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K set resources deploy hungry -n c0208 --limits=memory=256Mi
$K rollout status deploy/hungry -n c0208 --timeout=120s
