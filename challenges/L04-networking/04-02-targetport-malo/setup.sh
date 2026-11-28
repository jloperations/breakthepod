set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0402
$K create deploy web -n c0402 --image=nginx:1.27-alpine --replicas=2
$K rollout status deploy/web -n c0402 --timeout=120s

$K expose deploy web -n c0402 --port=80 --target-port=8080
$K run client -n c0402 --image=busybox:1.37 -- sleep 3600
$K wait pod/client -n c0402 --for=condition=Ready --timeout=90s
