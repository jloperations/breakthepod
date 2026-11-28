K="kubectl --context $KUBECONFIG_CONTEXT"
kubectl config delete-context lab-dev >/dev/null 2>&1 || true
