set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create service externalname legacy -n c0403 --external-name legacy.example.internal
