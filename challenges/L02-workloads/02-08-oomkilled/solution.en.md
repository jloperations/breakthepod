The kernel kills with SIGKILL (137, `OOMKilled`) any container that exceeds `limits.memory`. Measure real usage (`kubectl top`, Prometheus) before setting limits.

```bash
$K set resources deploy hungry -n c0208 --limits=memory=256Mi
$K rollout status deploy/hungry -n c0208 --timeout=120s
```
