## Pista 1
Los campos de política están en `spec` del CronJob.
## Pista 2
`concurrencyPolicy: Forbid`.
## Pista 3
`kubectl create cronjob report -n c0206 --image=busybox:1.37 --schedule='* * * * *' -- date` y luego `kubectl patch` de los 3 campos.
