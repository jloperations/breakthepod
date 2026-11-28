## Pista 1
Hay un modo de que kubectl imprima el YAML sin enviarlo al servidor.
## Pista 2
`--dry-run=client -o yaml` en `kubectl create deployment`.
## Pista 3
`kubectl create deploy web -n c0106 --image=nginx:1.27-alpine --replicas=3 --dry-run=client -o yaml > ~/.k8slab/work/01-06/web.yaml && kubectl apply -f ~/.k8slab/work/01-06/web.yaml`
