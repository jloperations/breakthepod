## Hint 1
There is a mode in which kubectl prints the YAML without sending it to the server.
## Hint 2
`--dry-run=client -o yaml` on `kubectl create deployment`.
## Hint 3
`kubectl create deploy web -n c0106 --image=nginx:1.27-alpine --replicas=3 --dry-run=client -o yaml > ~/.k8slab/work/01-06/web.yaml && kubectl apply -f ~/.k8slab/work/01-06/web.yaml`
