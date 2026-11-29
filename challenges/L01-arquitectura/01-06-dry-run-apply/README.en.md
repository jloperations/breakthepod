# 01-06 · From dry-run to apply

## Context
Writing YAML by hand is slow. `kubectl create … --dry-run=client -o yaml` **generates** the manifest without creating anything, and `kubectl apply -f` applies it declaratively (what you applied is recorded). It is the basic flow for versioning manifests.

## Situation
You want a Deployment saved in a file, reviewable, before touching the cluster.

## What you need to achieve
- A file `~/.k8slab/work/01-06/web.yaml` with a Deployment `web`: image `nginx:1.27-alpine`, **3 replicas**, namespace `c0106`.
- The file generated with `--dry-run`, not written from scratch by hand.
- The deployment created in the cluster with `kubectl apply -f`.

## Where to work
`kubectl -n c0106 …` and output redirection (`> file`).
