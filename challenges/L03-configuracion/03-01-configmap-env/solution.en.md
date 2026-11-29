`envFrom` loads every key; `env.valueFrom.configMapKeyRef` loads one. Variables are read at startup: changing the ConfigMap does not update a running pod.

```bash
$K create cm app-config -n c0301 --from-literal=LOG_LEVEL=debug --from-literal=REGION=eu-west-1
$K apply -n c0301 -f - <<'YAML'
apiVersion: v1
kind: Pod
metadata: {name: app}
spec:
  containers:
  - name: app
    image: busybox:1.37
    command: [sleep, "3600"]
    envFrom: [{configMapRef: {name: app-config}}]
YAML
$K wait pod/app -n c0301 --for=condition=Ready --timeout=90s
```
