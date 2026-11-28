set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K apply -n c0305 -f - <<'YAML'
apiVersion: v1
kind: ConfigMap
metadata: {name: flags}
immutable: true
data: {NEW_UI: "true"}
YAML
