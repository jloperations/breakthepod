set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K get pods -n c0105 -o jsonpath='{.items[*].spec.containers[*].image}' | tr ' ' '\n' | sort -u > $WORK/images.txt
