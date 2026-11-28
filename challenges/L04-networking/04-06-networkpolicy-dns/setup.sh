set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0406
$K create deploy web -n c0406 --image=nginx:1.27-alpine --replicas=2
$K rollout status deploy/web -n c0406 --timeout=120s

$K expose deploy web -n c0406 --port=80
$K run app -n c0406 --image=busybox:1.37 -- sleep 3600
$K wait pod/app -n c0406 --for=condition=Ready --timeout=90s
$K apply -n c0406 -f - <<'YAML'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: {name: deny-egress}
spec:
  podSelector: {matchLabels: {run: app}}
  policyTypes: [Egress]
YAML
sleep 5
