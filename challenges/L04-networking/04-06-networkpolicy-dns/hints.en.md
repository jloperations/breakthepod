## Hint 1
To resolve names, a pod needs to reach out to CoreDNS.
## Hint 2
CoreDNS: pods `k8s-app=kube-dns` in `kube-system`, port 53 UDP/TCP.
## Hint 3
Two egress policies on `run=app`: one to kube-dns:53 (namespaceSelector + podSelector) and another to `app=web`:80.
