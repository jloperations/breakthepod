set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create cm settings -n c0302 --from-literal=mode=fast
$K wait pod/web -n c0302 --for=condition=Ready --timeout=120s
