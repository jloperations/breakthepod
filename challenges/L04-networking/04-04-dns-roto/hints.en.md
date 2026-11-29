## Hint 1
Look at `cat /etc/resolv.conf` inside the pod and compare with another pod.
## Hint 2
The pod's `dnsPolicy`/`dnsConfig`. Pod DNS fields are immutable.
## Hint 3
Delete and recreate the pod with the default policy (`ClusterFirst`).
