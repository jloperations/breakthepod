set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
kubectl config set-context lab-dev --cluster=kind-k8slab --user=kind-k8slab --namespace=dev
