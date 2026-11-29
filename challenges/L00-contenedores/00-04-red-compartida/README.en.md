# 00-04 · Two containers, one network

## Context
Each container has its own isolated network (its *network namespace*). Docker lets a container **reuse another one's network**: they then share IP and `localhost`. That is exactly what a Kubernetes Pod does with its containers.

## Situation
There is already a container `lab00-web` running nginx. You want a "probe" that queries it over `localhost`, as if they were in the same pod.

## What you need to achieve
- A running container `lab00-probe` (image `busybox:1.37`, command `sleep 3600`).
- Sharing the network of `lab00-web`.
- `wget -qO- localhost`, run inside `lab00-probe`, must return the nginx page.

## Where to work
Your terminal, with `docker run` and `docker exec`.
