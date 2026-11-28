set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K rollout undo deploy/web -n c0202
$K rollout status deploy/web -n c0202 --timeout=120s
