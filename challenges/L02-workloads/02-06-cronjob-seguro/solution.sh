set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create cronjob report -n c0206 --image=busybox:1.37 --schedule='* * * * *' -- date
$K patch cronjob report -n c0206 -p '{"spec":{"concurrencyPolicy":"Forbid","successfulJobsHistoryLimit":1,"failedJobsHistoryLimit":1}}'
