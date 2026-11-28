NodePort abre el mismo puerto (30000-32767) en todos los nodos y lo enruta al Service. LoadBalancer y Gateway/Ingress se construyen sobre esta idea.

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
