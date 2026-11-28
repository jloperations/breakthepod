set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0207
$K run cache -n c0207 --image=nginx:1.27-alpine --labels=app=cache
$K wait pod/cache -n c0207 --for=condition=Ready --timeout=90s
$K apply -n c0207 -f - <<'YAML'
apiVersion: v1
kind: Pod
metadata: {name: app}
spec:
  initContainers:
  - name: wait-cache
    image: busybox:1.37
    command: [sh, -c, "until nslookup cache.c0207.svc.cluster.local; do echo esperando; sleep 2; done"]
  containers:
  - {name: app, image: "busybox:1.37", command: [sleep, "3600"]}
YAML
