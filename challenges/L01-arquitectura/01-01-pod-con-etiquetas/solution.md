```bash
kubectl create ns shop
kubectl run web -n shop --image=nginx:1.27-alpine --labels="app=web,tier=frontend"
```
**Por qué:** los namespaces aíslan recursos por nombre; las etiquetas son pares clave/valor que
Services, Deployments y NetworkPolicies usan para seleccionar pods. Ver [Labels](https://kubernetes.io/docs/concepts/overview/working-with-objects/labels/).
