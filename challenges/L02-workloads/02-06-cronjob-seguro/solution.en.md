`Forbid` avoids pile-ups if runs take longer than the interval; the history limits control how many old Jobs/pods remain.

```bash
$K create cronjob report -n c0206 --image=busybox:1.37 --schedule='* * * * *' -- date
$K patch cronjob report -n c0206 -p '{"spec":{"concurrencyPolicy":"Forbid","successfulJobsHistoryLimit":1,"failedJobsHistoryLimit":1}}'
```
