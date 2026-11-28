`defaultMode` fija los permisos de los ficheros del Secret montado. Con volúmenes, además, el contenido se actualiza en caliente (con variables de entorno no).

```bash
$K create secret generic tls-key -n c0304 --from-literal=key.pem=dummy
$K apply -n c0304 -f - <<'YAML'
apiVersion: v1
kind: Pod
metadata: {name: signer}
spec:
  containers:
  - name: signer
    image: busybox:1.37
    command: [sleep, "3600"]
    volumeMounts: [{name: keys, mountPath: /etc/keys, readOnly: true}]
  volumes:
  - name: keys
    secret: {secretName: tls-key, defaultMode: 0400}
YAML
$K wait pod/signer -n c0304 --for=condition=Ready --timeout=90s
```
