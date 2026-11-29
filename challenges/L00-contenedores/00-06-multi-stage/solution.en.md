The compiler layers do not travel to production: smaller size, smaller attack surface, faster pulls.

```bash
cat > $WORK/Dockerfile <<'EOF'
FROM golang:1.24-alpine AS build
WORKDIR /src
COPY main.go .
RUN CGO_ENABLED=0 go build -o /app main.go

FROM scratch
COPY --from=build /app /app
USER 10001
ENTRYPOINT ["/app"]
EOF
docker build -q -t localhost:5001/lab/gohello:1 $WORK >/dev/null
```
