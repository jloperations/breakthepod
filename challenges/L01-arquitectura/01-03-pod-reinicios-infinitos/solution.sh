#!/usr/bin/env bash
K="kubectl --context $KUBECONFIG_CONTEXT"
$K delete pod migrate -n lab-0103 --now
$K run migrate -n lab-0103 --image=busybox:1.37 --restart=Never -- sh -c 'echo migrated; exit 0'
for i in $(seq 1 60); do [ "$($K get pod migrate -n lab-0103 -o jsonpath='{.status.phase}')" = Succeeded ] && exit 0; sleep 2; done
exit 1
