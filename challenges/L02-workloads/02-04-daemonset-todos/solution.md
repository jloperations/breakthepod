El control-plane lleva el taint `node-role.kubernetes.io/control-plane:NoSchedule`. Los agentes de monitorización/CNI lo toleran para cubrir todos los nodos.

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
