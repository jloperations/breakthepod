## Hint 1
The policy fields are in the CronJob `spec`.
## Hint 2
`concurrencyPolicy: Forbid`.
## Hint 3
`kubectl create cronjob report -n c0206 --image=busybox:1.37 --schedule='* * * * *' -- date` and then `kubectl patch` the 3 fields.
