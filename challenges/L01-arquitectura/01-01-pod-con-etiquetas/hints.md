## Pista 1
Los namespaces se crean con `kubectl create namespace`.
## Pista 2
`kubectl run` crea un pod; mira las opciones `--image` y `--labels`.
## Pista 3
`kubectl run web -n shop --image=nginx:1.27-alpine --labels="app=web,tier=frontend"`
