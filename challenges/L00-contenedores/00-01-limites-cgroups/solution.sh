set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
docker run -d --name lab00-limits --memory=64m --cpus=0.5 busybox:1.37 sleep 3600
