## Pista 1
`kubectl create configmap --from-literal`.
## Pista 2
Hay una forma de inyectar un ConfigMap entero: `envFrom`.
## Pista 3
Pod con `envFrom: [{configMapRef: {name: app-config}}]`.
