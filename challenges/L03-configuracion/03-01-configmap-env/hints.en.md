## Hint 1
`kubectl create configmap --from-literal`.
## Hint 2
There is a way to inject a whole ConfigMap: `envFrom`.
## Hint 3
Pod with `envFrom: [{configMapRef: {name: app-config}}]`.
