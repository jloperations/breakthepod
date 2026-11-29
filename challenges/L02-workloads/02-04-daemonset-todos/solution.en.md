The control-plane carries the taint `node-role.kubernetes.io/control-plane:NoSchedule`. Monitoring/CNI agents tolerate it to cover every node.

```bash
$K apply -n c0204 -f - <<'YAML'
apiVersion: apps/v1
kind: DaemonSet
metadata: {name: agent}
spec:
  selector: {matchLabels: {app: agent}}
  template:
    metadata: {labels: {app: agent}}
    spec:
      tolerations: [{operator: Exists, effect: NoSchedule}]
      containers:
      - {name: agent, image: "busybox:1.37", command: [sleep, "3600"]}
YAML
$K rollout status ds/agent -n c0204 --timeout=120s
```
