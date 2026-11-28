set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0201
$K create deploy web -n c0201 --image=nginx:1.26-alpine --replicas=3
$K rollout status deploy/web -n c0201 --timeout=120s
