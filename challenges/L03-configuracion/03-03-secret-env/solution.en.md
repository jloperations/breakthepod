A Secret is a separate object (its own RBAC, can be encrypted in etcd). Careful: base64 is not encryption. Mounting them as volumes is better than variables (environments end up in logs and dumps).

```bash
$K create secret generic db-cred -n c0303 --from-literal=user=admin --from-literal=password=Sup3rS3cret
$K apply -n c0303 -f - <<'YAML'
apiVersion: v1
kind: Pod
metadata: {name: client}
spec:
  containers:
  - name: client
    image: busybox:1.37
    command: [sleep, "3600"]
    env:
    - {name: DB_USER, valueFrom: {secretKeyRef: {name: db-cred, key: user}}}
    - {name: DB_PASSWORD, valueFrom: {secretKeyRef: {name: db-cred, key: password}}}
YAML
$K wait pod/client -n c0303 --for=condition=Ready --timeout=90s
```
