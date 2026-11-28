set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K label pods -n c0107 -l app=api env=prod
