`CreateContainerConfigError` aparece cuando el kubelet no puede montar la configuración (ConfigMap/Secret/clave inexistente). Al crearse el objeto, el kubelet reintenta solo.

```bash
$K create cm settings -n c0302 --from-literal=mode=fast
$K wait pod/web -n c0302 --for=condition=Ready --timeout=120s
```
