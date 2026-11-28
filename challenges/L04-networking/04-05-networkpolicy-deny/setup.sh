set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0405
$K create deploy web -n c0405 --image=nginx:1.27-alpine --replicas=2
$K rollout status deploy/web -n c0405 --timeout=120s

$K expose deploy web -n c0405 --port=80
$K run client-ok -n c0405 --image=busybox:1.37 --labels=role=allowed -- sleep 3600
$K run client-bad -n c0405 --image=busybox:1.37 --labels=role=other -- sleep 3600
$K wait pod/client-ok pod/client-bad -n c0405 --for=condition=Ready --timeout=90s
