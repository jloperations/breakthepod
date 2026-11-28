`maxUnavailable: 0` + `maxSurge: 1` garantiza capacidad completa durante el rollout a costa de un pod extra temporal.

```bash
$K patch deploy web -n c0201 -p '{"spec":{"strategy":{"rollingUpdate":{"maxSurge":1,"maxUnavailable":0}}}}'
$K set image deploy/web nginx=nginx:1.27-alpine -n c0201
$K rollout status deploy/web -n c0201 --timeout=120s
```
