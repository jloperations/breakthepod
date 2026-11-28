cert-manager automatiza emisión y renovación. `renewBefore` marca cuándo reemitir; con CA propia (selfsigned → CA → issuer) tienes PKI interna sin depender de internet.

```bash
$K apply -n c0408 -f - <<'YAML'
apiVersion: cert-manager.io/v1
kind: Certificate
metadata: {name: web-tls}
spec:
  secretName: web-tls
  dnsNames: [web.lab.local]
  duration: 24h
  renewBefore: 8h
  issuerRef: {name: lab-ca, kind: ClusterIssuer}
YAML
$K wait certificate/web-tls -n c0408 --for=condition=Ready --timeout=120s
```
