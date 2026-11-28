Un *context* es la terna cluster + usuario + namespace dentro del kubeconfig. Cambiar de contexto (`use-context`) evita errores de entorno.

```bash
kubectl config set-context lab-dev --cluster=kind-k8slab --user=kind-k8slab --namespace=dev
```
