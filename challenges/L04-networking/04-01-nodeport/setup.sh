set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0401
$K create deploy web -n c0401 --image=nginx:1.27-alpine --replicas=2
$K rollout status deploy/web -n c0401 --timeout=120s
