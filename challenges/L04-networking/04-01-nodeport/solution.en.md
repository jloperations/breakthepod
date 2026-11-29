NodePort opens the same port (30000-32767) on every node and routes it to the Service. LoadBalancer and Gateway/Ingress build on this idea.

```bash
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
```
