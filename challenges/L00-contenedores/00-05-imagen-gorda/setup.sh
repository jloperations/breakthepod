set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
mkdir -p $WORK; rm -f $WORK/.dockerignore
head -c 52428800 /dev/zero > $WORK/big.bin
echo hola > $WORK/app.txt
cat > $WORK/Dockerfile <<'EOF'
FROM alpine:3.21
COPY . /app
CMD ["cat","/app/app.txt"]
EOF
docker build -q -t localhost:5001/lab/bloated:1 $WORK >/dev/null
