The Service selector was `app: api-server`, but the pods carry `app: api`; with no match, the
Service has no endpoints (`kubectl get endpoints api -n lab-0102`).
Fix: `kubectl patch svc api -n lab-0102 -p '{"spec":{"selector":{"app":"api"}}}'`.
See [Service](https://kubernetes.io/docs/concepts/services-networking/service/).
