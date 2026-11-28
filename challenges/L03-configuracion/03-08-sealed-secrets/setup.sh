set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0308
if ! $K get deploy sealed-secrets-controller -n kube-system >/dev/null 2>&1; then
  $K apply -f https://github.com/bitnami-labs/sealed-secrets/releases/download/v0.41.2/controller.yaml
fi
$K rollout status deploy/sealed-secrets-controller -n kube-system --timeout=240s
