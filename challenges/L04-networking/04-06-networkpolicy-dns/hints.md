## Pista 1
Para resolver nombres, un pod necesita salir hacia CoreDNS.
## Pista 2
CoreDNS: pods `k8s-app=kube-dns` en `kube-system`, puerto 53 UDP/TCP.
## Pista 3
Dos políticas de egress sobre `run=app`: una a kube-dns:53 (namespaceSelector + podSelector) y otra a `app=web`:80.
