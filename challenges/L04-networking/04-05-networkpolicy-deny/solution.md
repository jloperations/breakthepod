Sin NetworkPolicy, todo el tráfico está permitido. Al seleccionar un pod con una política de Ingress, solo entra lo que alguna política permita explícitamente. Cilium lo aplica con eBPF.

```bash
$K apply -n c0405 -f - <<'YAML'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: {name: default-deny-ingress}
spec:
  podSelector: {}
  policyTypes: [Ingress]
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: {name: allow-web-from-allowed}
spec:
  podSelector: {matchLabels: {app: web}}
  policyTypes: [Ingress]
  ingress:
  - from: [{podSelector: {matchLabels: {role: allowed}}}]
    ports: [{port: 80, protocol: TCP}]
YAML
sleep 5
```
