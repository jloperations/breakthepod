`backendRefs` weights are relative; the split is probabilistic. Gateway API (GA) is the successor of Ingress: separate roles (GatewayClass/Gateway/Route), TLS, splitting and more. Ingress-nginx was retired in 2026, which is why the lab uses Gateway API with Cilium.

```bash
$K apply -n c0407 -f - <<'YAML'
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata: {name: split}
spec:
  parentRefs: [{name: gw}]
  rules:
  - backendRefs:
    - {name: web-v1, port: 80, weight: 80}
    - {name: web-v2, port: 80, weight: 20}
YAML
sleep 5
```
