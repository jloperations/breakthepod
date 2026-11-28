set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0208
$K apply -n c0208 -f - <<'YAML'
apiVersion: apps/v1
kind: Deployment
metadata: {name: hungry}
spec:
  replicas: 1
  selector: {matchLabels: {app: hungry}}
  template:
    metadata: {labels: {app: hungry}}
    spec:
      containers:
      - name: hungry
        image: busybox:1.37
        command: [sh, -c, 'a=$(head -c 60000000 /dev/zero | tr "\0" x); sleep 3600']
        resources: {limits: {memory: 20Mi}}
YAML
sleep 20
