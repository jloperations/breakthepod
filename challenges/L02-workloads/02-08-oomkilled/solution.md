El kernel mata con SIGKILL (137, `OOMKilled`) al contenedor que supera `limits.memory`. Mide el uso real (`kubectl top`, Prometheus) antes de fijar límites.

```bash
$K set resources deploy hungry -n c0208 --limits=memory=256Mi
$K rollout status deploy/hungry -n c0208 --timeout=120s
```
