`restartPolicy: Always` (the default) restarts the container even if it exits with 0. For run-once
tasks use `Never` or `OnFailure` (or a Job). Since the field is immutable, you recreate the pod.
See [Restart policy](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy).
