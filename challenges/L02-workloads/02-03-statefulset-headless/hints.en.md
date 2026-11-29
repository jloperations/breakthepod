## Hint 1
A StatefulSet needs a Service that gives it per-pod DNS.
## Hint 2
Headless = `clusterIP: None`; `serviceName` points to it.
## Hint 3
Apply a `clusterIP: None` Service with selector `app: db` and a StatefulSet with `serviceName: db`, `replicas: 3`.
