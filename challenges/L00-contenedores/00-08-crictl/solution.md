`crictl` es el cliente CRI genérico: sirve con containerd o CRI-O. Es la herramienta para depurar a nivel de nodo cuando `kubectl` no basta (CKA).

```bash
docker exec k8slab-worker crictl pull localhost:5001/lab/crictl-demo:1
```
