`dnsPolicy: None` ignora el DNS del clúster (CoreDNS) y usa solo el `dnsConfig`. Con `ClusterFirst` (por defecto) el resolv.conf apunta al Service `kube-dns` y trae `search` y `ndots:5`.

```bash
$K delete pod dns-victim -n c0404 --now
$K run dns-victim -n c0404 --image=busybox:1.37 -- sleep 3600
$K wait pod/dns-victim -n c0404 --for=condition=Ready --timeout=90s
```
