Without a NetworkPolicy, all traffic is allowed. Once a pod is selected by an Ingress policy, only what some policy explicitly allows gets in. Cilium enforces it with eBPF.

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
