## Hint 1
`kubectl create secret generic`.
## Hint 2
In the pod: `env[].valueFrom.secretKeyRef`.
## Hint 3
Two `env` entries with `secretKeyRef: {name: db-cred, key: ...}`.
