set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
mkdir -p $WORK
cat > $WORK/main.go <<'EOF'
package main
import "fmt"
func main() { fmt.Println("hola desde go") }
EOF
cat > $WORK/Dockerfile <<'EOF'
FROM golang:1.24-alpine
WORKDIR /src
COPY main.go .
RUN go build -o /app main.go
CMD ["/app"]
EOF
docker build -q -t localhost:5001/lab/gohello:1 $WORK >/dev/null
