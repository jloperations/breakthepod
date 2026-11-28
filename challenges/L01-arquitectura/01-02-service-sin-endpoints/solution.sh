#!/usr/bin/env bash
kubectl --context "$KUBECONFIG_CONTEXT" patch svc api -n lab-0102 -p '{"spec":{"selector":{"app":"api"}}}'
sleep 2
