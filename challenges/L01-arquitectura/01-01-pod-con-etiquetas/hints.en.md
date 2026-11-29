## Hint 1
Namespaces are created with `kubectl create namespace`.
## Hint 2
`kubectl run` creates a pod; look at the `--image` and `--labels` options.
## Hint 3
`kubectl run web -n shop --image=nginx:1.27-alpine --labels="app=web,tier=frontend"`
