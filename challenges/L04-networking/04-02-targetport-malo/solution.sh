set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K patch svc web -n c0402 --type=json -p '[{"op":"replace","path":"/spec/ports/0/targetPort","value":80}]'
sleep 3
