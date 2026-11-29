The Downward API exposes the pod's own metadata (name, namespace, IP, node, labels, limits) without needing API access.

```bash
$K apply -n c0306 -f - <<'YAML'
apiVersion: v1
kind: Pod
metadata: {name: whoami}
spec:
  containers:
  - name: whoami
    image: busybox:1.37
    command: [sleep, "3600"]
    env:
    - {name: POD_NAME, valueFrom: {fieldRef: {fieldPath: metadata.name}}}
    - {name: NODE_NAME, valueFrom: {fieldRef: {fieldPath: spec.nodeName}}}
YAML
$K wait pod/whoami -n c0306 --for=condition=Ready --timeout=90s
```
