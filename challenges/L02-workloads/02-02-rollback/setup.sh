set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0202
$K create deploy web -n c0202 --image=nginx:1.27-alpine --replicas=2
$K rollout status deploy/web -n c0202 --timeout=120s
$K set image deploy/web nginx=nginx:9.99 -n c0202
sleep 3
