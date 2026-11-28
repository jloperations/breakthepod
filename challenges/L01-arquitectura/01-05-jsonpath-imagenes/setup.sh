set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0105
rm -f $WORK/images.txt
$K run a -n c0105 --image=nginx:1.27-alpine -- sleep 3600
$K run b -n c0105 --image=busybox:1.37 -- sleep 3600
$K run c -n c0105 --image=busybox:1.37 -- sleep 3600
$K run d -n c0105 --image=redis:7-alpine -- sleep 3600
