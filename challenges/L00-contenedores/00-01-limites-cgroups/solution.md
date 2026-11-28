Un contenedor es un proceso Linux aislado con *namespaces* y limitado con *cgroups*. `--memory` y `--cpus` escriben en los cgroups; es lo mismo que luego hacen `resources.limits` en Kubernetes.

```bash
docker run -d --name lab00-limits --memory=64m --cpus=0.5 busybox:1.37 sleep 3600
```
