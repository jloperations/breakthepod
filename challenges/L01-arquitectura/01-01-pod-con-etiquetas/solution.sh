#!/usr/bin/env bash
kubectl --context "$KUBECONFIG_CONTEXT" create ns shop
kubectl --context "$KUBECONFIG_CONTEXT" run web -n shop --image=nginx:1.27-alpine --labels="app=web,tier=frontend"
kubectl --context "$KUBECONFIG_CONTEXT" wait pod/web -n shop --for=condition=Ready --timeout=120s
