# 03-06 · The pod that knows who it is

## Context
The **Downward API** lets a container learn about its own pod (name, namespace, IP, node, labels…) without querying the API. Values are passed as environment variables with `valueFrom.fieldRef`.

## Situation
An app needs to include its pod name and the node it runs on in its logs, and those values differ per pod, so they cannot be typed by hand.

## What you need to achieve
In `c0306`, a pod `whoami` (`busybox:1.37`, command `sleep 3600`) with:
- `POD_NAME` = the pod name.
- `NODE_NAME` = the node it runs on.
- Both obtained from the Kubernetes API (`fieldRef`), not typed by hand.

## Where to work
`kubectl -n c0306 …`. Look at `kubectl explain pod.spec.containers.env.valueFrom.fieldRef`.
