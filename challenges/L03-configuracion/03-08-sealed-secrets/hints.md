## Pista 1
`kubeseal` cifra con la clave pública del controlador.
## Pista 2
Genera el Secret en local con `--dry-run=client -o yaml` y pásalo por `kubeseal`.
## Pista 3
`kubectl create secret generic api-key -n c0308 --from-literal=token=abc123 --dry-run=client -o yaml | kubeseal --controller-name sealed-secrets-controller --controller-namespace kube-system -o yaml | kubectl apply -f -`
