## Pista 1
`kubectl create job` no tiene flags para todo. Genera YAML y edítalo.
## Pista 2
Campos: `completions`, `parallelism`, `backoffLimit`.
## Pista 3
Aplica un Job con `completions: 6`, `parallelism: 2`, `backoffLimit: 1`.
