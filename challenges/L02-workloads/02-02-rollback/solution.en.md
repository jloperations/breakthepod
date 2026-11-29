The Deployment keeps old ReplicaSets (`revisionHistoryLimit`) so it can roll back instantly. With the default `maxUnavailable` (25%) the service never went fully down.

```bash
$K rollout undo deploy/web -n c0202
$K rollout status deploy/web -n c0202 --timeout=120s
```
