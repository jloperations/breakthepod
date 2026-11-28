`Forbid` evita acumulación si las ejecuciones tardan más que el intervalo; los límites de historial controlan cuántos Jobs/pods antiguos quedan.

```bash
$K create cronjob report -n c0206 --image=busybox:1.37 --schedule='* * * * *' -- date
$K patch cronjob report -n c0206 -p '{"spec":{"concurrencyPolicy":"Forbid","successfulJobsHistoryLimit":1,"failedJobsHistoryLimit":1}}'
```
