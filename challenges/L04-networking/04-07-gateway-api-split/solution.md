Los pesos de `backendRefs` son relativos; el reparto es probabilístico. Gateway API (GA) es el sucesor de Ingress: roles separados (GatewayClass/Gateway/Route), TLS, splitting y más. Ingress-nginx fue retirado en 2026, por eso el laboratorio usa Gateway API con Cilium.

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
