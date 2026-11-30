A *context* is the cluster + user + namespace triple inside the kubeconfig. Switching contexts (`use-context`) is how you avoid environment mix-ups.

```bash
kubectl config set-context lab-dev --cluster=kind-btp --user=kind-btp --namespace=dev
```
