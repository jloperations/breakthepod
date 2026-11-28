Los StatefulSets dan identidad estable (nombre ordinal, DNS `db-0.db`) y arranque ordenado. El Service headless crea los registros DNS por pod.

```bash
$K apply -n c0203 -f - <<'YAML'
apiVersion: v1
kind: Service
metadata: {name: db}
spec:
  clusterIP: None
  selector: {app: db}
  ports: [{port: 5432}]
---
apiVersion: apps/v1
kind: StatefulSet
metadata: {name: db}
spec:
  serviceName: db
  replicas: 3
  selector: {matchLabels: {app: db}}
  template:
    metadata: {labels: {app: db}}
    spec:
      containers:
      - {name: db, image: "busybox:1.37", command: [sleep, "3600"]}
YAML
$K rollout status sts/db -n c0203 --timeout=180s
```
