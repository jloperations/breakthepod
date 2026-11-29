`crictl` is the generic CRI client: it works with containerd or CRI-O. It is the tool for node-level debugging when `kubectl` is not enough (CKA).

```bash
docker exec k8slab-worker crictl pull localhost:5001/lab/crictl-demo:1
```
