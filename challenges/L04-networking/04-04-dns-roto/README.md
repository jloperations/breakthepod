# 04-04 · El pod que no resuelve nombres

## Contexto
Dentro de un pod, los nombres de Services (`web`, `web.ns.svc.cluster.local`) se resuelven consultando el DNS del clúster (CoreDNS). Cada pod recibe su configuración de DNS al crearse, y se puede ver en `/etc/resolv.conf`.

## Situación
**09:55** — Desde el pod `dns-victim` de `c0404` ningún nombre del clúster se resuelve (`nslookup kubernetes.default.svc.cluster.local` falla), pero otros pods del mismo clúster sí lo logran.

## Qué tienes que conseguir
- Que `nslookup kubernetes.default.svc.cluster.local` funcione desde `dns-victim`.
- Conservando el nombre del pod (`busybox:1.37`, comando `sleep 3600`).

## Dónde trabajar
`kubectl -n c0404 exec dns-victim -- cat /etc/resolv.conf` y compáralo con el de un pod sano. Algunos campos del pod no se pueden editar en caliente: puede que debas recrearlo.
