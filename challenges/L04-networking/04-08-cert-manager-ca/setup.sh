set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
helm repo add jetstack https://charts.jetstack.io >/dev/null 2>&1 || true
helm repo update >/dev/null
if ! $K get ns cert-manager >/dev/null 2>&1; then
  helm upgrade --install cert-manager jetstack/cert-manager --version v1.21.3 -n cert-manager --create-namespace --set crds.enabled=true --wait --timeout 6m --kube-context $KUBECONFIG_CONTEXT
fi
$K apply -f - <<'YAML'
apiVersion: cert-manager.io/v1
kind: ClusterIssuer
metadata: {name: selfsigned}
spec: {selfSigned: {}}
---
apiVersion: cert-manager.io/v1
kind: Certificate
metadata: {name: lab-ca, namespace: cert-manager}
spec:
  isCA: true
  commonName: lab-ca
  secretName: lab-ca-secret
  privateKey: {algorithm: ECDSA, size: 256}
  issuerRef: {name: selfsigned, kind: ClusterIssuer}
---
apiVersion: cert-manager.io/v1
kind: ClusterIssuer
metadata: {name: lab-ca}
spec: {ca: {secretName: lab-ca-secret}}
YAML
$K wait clusterissuer/lab-ca --for=condition=Ready --timeout=120s
$K create ns c0408
