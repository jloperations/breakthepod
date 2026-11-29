# 00-03 · Mutable tags, immutable digests

## Context
A **tag** (`app:1`) is a label that can move: tomorrow it may point to a different image. A **digest** (`app@sha256:…`) identifies specific content and never changes. Reproducible deployments use the digest.

## Situation
The release team wants to guarantee the pod always runs exactly the same image, even if someone republishes `lab/app:1`.

## What you need to achieve
- In namespace `c0003`, a pod named `pinned`.
- Using the image `localhost:5001/lab/app` **referenced by digest**, not by tag.
- The digest must be that of the image published in the registry.
- The pod must end up `Running`.

> Note: the image is a `busybox` with no process of its own; without a command it starts and exits immediately. Pass it `sleep 3600` to keep it alive.

## Where to work
With `kubectl -n c0003 …`. The digest is saved in `~/.k8slab/work/00-03/digest`; `crane digest localhost:5001/lab/app:1` also gives it. Remember: an image by digest is written `repository@sha256:…`, and it must be a **Pod**, not a Deployment.
