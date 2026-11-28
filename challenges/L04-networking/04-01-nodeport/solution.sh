set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K apply -n c0401 -f - <<'YAML'
apiVersion: v1
kind: Service
metadata: {name: web}
spec:
  type: NodePort
  selector: {app: web}
  ports: [{port: 80, targetPort: 80, nodePort: 30080}]
YAML
sleep 3
