## Pista 1
Un `Certificate` describe lo que quieres; cert-manager lo materializa en un Secret.
## Pista 2
Campos: `dnsNames`, `issuerRef`, `secretName`, `duration`, `renewBefore`.
## Pista 3
`kind: Certificate`, `apiVersion: cert-manager.io/v1`, issuerRef `{name: lab-ca, kind: ClusterIssuer}`.
