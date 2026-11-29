`CreateContainerConfigError` shows up when the kubelet cannot assemble the configuration (missing ConfigMap/Secret/key). Once the object is created, the kubelet retries by itself.

```bash
$K create cm settings -n c0302 --from-literal=mode=fast
$K wait pod/web -n c0302 --for=condition=Ready --timeout=120s
```
