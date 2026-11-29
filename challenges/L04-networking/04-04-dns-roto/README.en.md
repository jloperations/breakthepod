# 04-04 · The pod that cannot resolve names

## Context
Inside a pod, Service names (`web`, `web.ns.svc.cluster.local`) are resolved by querying the cluster DNS (CoreDNS). Each pod gets its DNS configuration at creation, and you can see it in `/etc/resolv.conf`.

## Situation
**09:55** — From pod `dns-victim` in `c0404` no cluster name resolves (`nslookup kubernetes.default.svc.cluster.local` fails), but other pods in the same cluster manage fine.

## What you need to achieve
- `nslookup kubernetes.default.svc.cluster.local` must work from `dns-victim`.
- Keeping the pod name (`busybox:1.37`, command `sleep 3600`).

## Where to work
`kubectl -n c0404 exec dns-victim -- cat /etc/resolv.conf` and compare it with a healthy pod's. Some pod fields cannot be edited live: you may have to recreate it.
