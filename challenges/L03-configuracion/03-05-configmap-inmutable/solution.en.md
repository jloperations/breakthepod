Immutable ConfigMaps/Secrets protect against accidental changes and reduce apiserver load (the kubelet does not watch them). To change one, create another and update the reference.

```bash
$K apply -n c0305 -f - <<'YAML'
apiVersion: v1
kind: ConfigMap
metadata: {name: flags}
immutable: true
data: {NEW_UI: "true"}
YAML
```
