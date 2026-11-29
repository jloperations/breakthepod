cert-manager automates issuance and renewal. `renewBefore` sets when to reissue; with your own CA (selfsigned → CA → issuer) you get an internal PKI without depending on the internet.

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
