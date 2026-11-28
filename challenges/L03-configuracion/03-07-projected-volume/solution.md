Los volúmenes projected fusionan ConfigMaps, Secrets, Downward API y tokens de ServiceAccount en un único montaje.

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
