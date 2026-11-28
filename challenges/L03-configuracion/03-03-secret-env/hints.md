## Pista 1
`kubectl create secret generic`.
## Pista 2
En el pod: `env[].valueFrom.secretKeyRef`.
## Pista 3
Dos entradas `env` con `secretKeyRef: {name: db-cred, key: ...}`.
