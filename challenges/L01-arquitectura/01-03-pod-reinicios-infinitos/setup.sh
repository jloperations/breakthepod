#!/usr/bin/env bash
set -e
K="kubectl --context $KUBECONFIG_CONTEXT"
$K create ns lab-0103
$K run migrate -n lab-0103 --image=busybox:1.37 --restart=Always -- sh -c 'echo migrated; exit 0'
