set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
docker exec btp-registry rm -rf /var/lib/registry/docker/registry/v2/repositories/lab/tools
