set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K expose pod cache -n c0207 --port=80 --name=cache
$K wait pod/app -n c0207 --for=condition=Ready --timeout=120s
