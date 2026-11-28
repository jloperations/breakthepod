set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K delete pod dns-victim -n c0404 --now
$K run dns-victim -n c0404 --image=busybox:1.37 -- sleep 3600
$K wait pod/dns-victim -n c0404 --for=condition=Ready --timeout=90s
