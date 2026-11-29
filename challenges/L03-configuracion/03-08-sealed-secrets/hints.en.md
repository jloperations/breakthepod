## Hint 1
`kubeseal` encrypts with the controller's public key.
## Hint 2
Generate the Secret locally with `--dry-run=client -o yaml` and run it through `kubeseal`.
## Hint 3
`kubectl create secret generic api-key -n c0308 --from-literal=token=abc123 --dry-run=client -o yaml | kubeseal --controller-name sealed-secrets-controller --controller-namespace kube-system -o yaml | kubectl apply -f -`
