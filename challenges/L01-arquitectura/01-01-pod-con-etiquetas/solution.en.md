```bash
kubectl create ns shop
kubectl run web -n shop --image=nginx:1.27-alpine --labels="app=web,tier=frontend"
```
**Why:** namespaces isolate resources by name; labels are key/value pairs that
Services, Deployments and NetworkPolicies use to select pods. See [Labels](https://kubernetes.io/docs/concepts/overview/working-with-objects/labels/).
