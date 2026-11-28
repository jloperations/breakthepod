set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K apply -n c0205 -f - <<'YAML'
apiVersion: batch/v1
kind: Job
metadata: {name: batch}
spec:
  completions: 6
  parallelism: 2
  backoffLimit: 1
  template:
    spec:
      restartPolicy: Never
      containers:
      - {name: w, image: "busybox:1.37", command: [sh, -c, "sleep 2"]}
YAML
$K wait --for=condition=complete job/batch -n c0205 --timeout=180s
