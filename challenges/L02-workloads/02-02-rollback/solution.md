El Deployment conserva ReplicaSets antiguos (`revisionHistoryLimit`) para poder volver atrás al instante. Con `maxUnavailable` por defecto (25 %) el servicio no cayó del todo.

```bash
$K rollout undo deploy/web -n c0202
$K rollout status deploy/web -n c0202 --timeout=120s
```
