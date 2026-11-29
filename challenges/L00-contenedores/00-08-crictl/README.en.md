# 00-08 · Preloading an image on a node

## Context
Kubernetes nodes do not use `docker`: they run containers with **containerd**, managed with the `crictl` tool. In this lab each node is itself a Docker container, so `crictl` runs *inside* it.

## Situation
The image `localhost:5001/lab/crictl-demo:1` is in the local registry, but node `k8slab-worker` has not pulled it yet.

## What you need to achieve
- `k8slab-worker` must have the `lab/crictl-demo` image in its containerd store.
- Do it with `crictl`, not with `docker pull` on your machine.

## Where to work
Get in with `docker exec k8slab-worker …`. `crictl images` shows what is on the node.
