A container is a Linux process isolated with *namespaces* and limited with *cgroups*. `--memory` and `--cpus` write to the cgroups; it is the same thing `resources.limits` does later in Kubernetes.

```bash
docker run -d --name lab00-limits --memory=64m --cpus=0.5 busybox:1.37 sleep 3600
```
