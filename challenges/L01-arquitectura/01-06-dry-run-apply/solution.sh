set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create deploy web -n c0106 --image=nginx:1.27-alpine --replicas=3 --dry-run=client -o yaml > $WORK/web.yaml
$K apply -f $WORK/web.yaml
