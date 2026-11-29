Projected volumes merge ConfigMaps, Secrets, Downward API and ServiceAccount tokens into a single mount.

```bash
$K apply -n c0307 -f - <<'YAML'
apiVersion: v1
kind: Pod
metadata: {name: bundle}
spec:
  containers:
  - name: bundle
    image: busybox:1.37
    command: [sleep, "3600"]
    volumeMounts: [{name: all, mountPath: /etc/all}]
  volumes:
  - name: all
    projected:
      sources:
      - configMap: {name: cfg}
      - secret: {name: sec}
YAML
$K wait pod/bundle -n c0307 --for=condition=Ready --timeout=90s
```
