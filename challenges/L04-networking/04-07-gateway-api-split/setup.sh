set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0407
for v in v1 v2; do
  $K create deploy web-$v -n c0407 --image=nginx:1.27-alpine
  $K expose deploy web-$v -n c0407 --port=80
done
$K apply -n c0407 -f - <<'YAML'
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata: {name: gw}
spec:
  gatewayClassName: cilium
  listeners: [{name: http, port: 80, protocol: HTTP}]
YAML
$K wait gateway/gw -n c0407 --for=condition=Programmed --timeout=120s
$K rollout status deploy/web-v1 deploy/web-v2 -n c0407 --timeout=120s 2>/dev/null || $K rollout status deploy/web-v1 -n c0407
