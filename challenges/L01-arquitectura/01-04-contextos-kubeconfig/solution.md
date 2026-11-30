Un *context* es la terna cluster + usuario + namespace dentro del kubeconfig. Cambiar de contexto (`use-context`) evita errores de entorno.

```bash
kubectl config set-context lab-dev --cluster=kind-btp --user=kind-btp --namespace=dev
```
