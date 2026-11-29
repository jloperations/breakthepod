## Hint 1
With restartPolicy `Always` the kubelet restarts the container even if it exits successfully.
## Hint 2
`restartPolicy` is immutable on a pod: you have to recreate it. Other options: `OnFailure` and `Never`.
## Hint 3
`kubectl delete pod migrate -n lab-0103` and `kubectl run migrate -n lab-0103 --image=busybox:1.37 --restart=Never -- sh -c 'echo migrated; exit 0'`
