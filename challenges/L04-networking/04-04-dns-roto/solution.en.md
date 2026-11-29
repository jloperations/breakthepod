`dnsPolicy: None` ignores the cluster DNS (CoreDNS) and uses only `dnsConfig`. With `ClusterFirst` (default) resolv.conf points to the `kube-dns` Service and carries `search` and `ndots:5`.

```bash
$K delete pod dns-victim -n c0404 --now
$K run dns-victim -n c0404 --image=busybox:1.37 -- sleep 3600
$K wait pod/dns-victim -n c0404 --for=condition=Ready --timeout=90s
```
