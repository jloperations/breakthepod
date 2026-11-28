set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns c0404
$K apply -n c0404 -f - <<'YAML'
apiVersion: v1
kind: Pod
metadata: {name: dns-victim}
spec:
  dnsPolicy: "None"
  dnsConfig: {nameservers: ["10.255.255.1"]}
  containers: [{name: c, image: "busybox:1.37", command: [sleep, "3600"]}]
YAML
$K wait pod/dns-victim -n c0404 --for=condition=Ready --timeout=90s
