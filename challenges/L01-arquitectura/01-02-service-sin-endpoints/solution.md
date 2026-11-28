El selector del Service era `app: api-server`, pero los pods llevan `app: api`; sin coincidencia, el
Service no tiene endpoints (`kubectl get endpoints api -n lab-0102`).
Arreglo: `kubectl patch svc api -n lab-0102 -p '{"spec":{"selector":{"app":"api"}}}'`.
Ver [Service](https://kubernetes.io/docs/concepts/services-networking/service/).
