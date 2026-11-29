## Hint 1
`kubectl get pods -o jsonpath=...` extracts fields.
## Hint 2
`{.items[*].spec.containers[*].image}` returns them all on one line.
## Hint 3
`kubectl get pods -n c0105 -o jsonpath='{.items[*].spec.containers[*].image}' | tr ' ' '\n' | sort -u > ~/.k8slab/work/01-05/images.txt`
