set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0302
$K apply -n c0302 -f - <<'YAML'
apiVersion: v1
kind: Pod
metadata: {name: web}
spec:
  containers:
  - name: web
    image: nginx:1.27-alpine
    env:
    - name: MODE
      valueFrom: {configMapKeyRef: {name: settings, key: mode}}
YAML
sleep 5
