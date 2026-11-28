## Pista 1
Mira `cat /etc/resolv.conf` dentro del pod y compáralo con otro pod.
## Pista 2
`dnsPolicy`/`dnsConfig` del pod. Los campos de DNS del pod son inmutables.
## Pista 3
Borra y recrea el pod con la política por defecto (`ClusterFirst`).
