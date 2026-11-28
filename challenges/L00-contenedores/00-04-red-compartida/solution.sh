set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
docker run -d --name lab00-probe --network container:lab00-web busybox:1.37 sleep 3600
