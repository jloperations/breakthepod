Por defecto un contenedor corre como root (UID 0). Si se escapa, es root en el host. `USER` lo evita; en Kubernetes lo refuerzas con `runAsNonRoot`.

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
