set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0108
$K run frontend -n c0108 --image=nginx:1.27-alpne
