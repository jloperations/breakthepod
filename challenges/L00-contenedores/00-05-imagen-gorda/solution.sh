set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
echo big.bin > $WORK/.dockerignore
docker build -q -t localhost:5001/lab/bloated:1 $WORK >/dev/null
