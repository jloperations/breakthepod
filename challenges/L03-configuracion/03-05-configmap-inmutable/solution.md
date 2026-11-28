Los ConfigMaps/Secrets inmutables protegen de cambios accidentales y reducen carga en el apiserver (kubelet no los vigila). Para cambiar, se crea otro y se actualiza la referencia.

```bash
$K apply -n c0305 -f - <<'YAML'
apiVersion: v1
kind: ConfigMap
metadata: {name: flags}
immutable: true
data: {NEW_UI: "true"}
YAML
```
