El SealedSecret está cifrado asimétricamente para ese clúster/namespace; solo el controlador puede descifrarlo, así que es seguro en git. (External Secrets Operator, alternativa con backend externo, se cubre en niveles posteriores.)

```bash
$K create secret generic api-key -n c0308 --from-literal=token=abc123 --dry-run=client -o yaml \
 | kubeseal --context $KUBECONFIG_CONTEXT --controller-name sealed-secrets-controller --controller-namespace kube-system -o yaml \
 | $K apply -f -
for i in $(seq 1 30); do $K get secret api-key -n c0308 >/dev/null 2>&1 && break; sleep 2; done
```
