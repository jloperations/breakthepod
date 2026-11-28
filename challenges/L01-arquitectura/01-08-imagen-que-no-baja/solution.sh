set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K set image pod/frontend frontend=nginx:1.27-alpine -n c0108
$K wait pod/frontend -n c0108 --for=condition=Ready --timeout=120s
