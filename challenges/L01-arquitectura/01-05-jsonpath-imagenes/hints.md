## Pista 1
`kubectl get pods -o jsonpath=...` extrae campos.
## Pista 2
`{.items[*].spec.containers[*].image}` devuelve todos en una línea.
## Pista 3
`kubectl get pods -n c0105 -o jsonpath='{.items[*].spec.containers[*].image}' | tr ' ' '\n' | sort -u > ~/.k8slab/work/01-05/images.txt`
