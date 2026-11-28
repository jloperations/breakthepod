La Downward API expone metadatos del propio pod (nombre, namespace, IP, nodo, labels, límites) sin necesitar acceso a la API.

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
