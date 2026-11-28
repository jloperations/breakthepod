#!/usr/bin/env bash
set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns lab-0102
$K apply -n lab-0102 -f - <<'YAML'
apiVersion: apps/v1
kind: Deployment
metadata: {name: api}
spec:
  replicas: 2
  selector: {matchLabels: {app: api}}
  template:
    metadata: {labels: {app: api}}
    spec:
      containers:
      - name: api
        image: nginx:1.27-alpine
        ports: [{containerPort: 80}]
---
apiVersion: v1
kind: Service
metadata: {name: api}
spec:
  selector: {app: api-server}
  ports: [{port: 80, targetPort: 80}]
YAML
$K rollout status deploy/api -n lab-0102 --timeout=120s
