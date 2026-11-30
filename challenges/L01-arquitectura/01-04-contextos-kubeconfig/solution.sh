set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
kubectl config set-context lab-dev --cluster=kind-btp --user=kind-btp --namespace=dev
