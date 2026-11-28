set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0106
rm -f $WORK/web.yaml
