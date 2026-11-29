## Hint 1
A `Certificate` describes what you want; cert-manager materialises it in a Secret.
## Hint 2
Fields: `dnsNames`, `issuerRef`, `secretName`, `duration`, `renewBefore`.
## Hint 3
`kind: Certificate`, `apiVersion: cert-manager.io/v1`, issuerRef `{name: lab-ca, kind: ClusterIssuer}`.
