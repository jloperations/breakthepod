set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0107
for n in api-1 api-2 web-1 db-1; do
  $K run $n -n c0107 --image=busybox:1.37 --labels="app=${n%-*}" -- sleep 3600
done
