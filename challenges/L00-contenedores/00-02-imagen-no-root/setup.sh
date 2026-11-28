set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
docker rmi -f localhost:5001/lab/hello:1 >/dev/null 2>&1 || true
mkdir -p $WORK
cat > $WORK/Dockerfile <<'EOF'
FROM alpine:3.21
COPY hello.sh /hello.sh
CMD ["sh","/hello.sh"]
EOF
echo 'echo hola' > $WORK/hello.sh
