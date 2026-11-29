By default a container runs as root (UID 0). If it escapes, it is root on the host. `USER` prevents that; in Kubernetes you reinforce it with `runAsNonRoot`.

```bash
cat > $WORK/Dockerfile <<'EOF'
FROM alpine:3.21
COPY hello.sh /hello.sh
USER 10001
CMD ["sh","/hello.sh"]
EOF
docker build -q -t localhost:5001/lab/hello:1 $WORK
docker push -q localhost:5001/lab/hello:1
```
