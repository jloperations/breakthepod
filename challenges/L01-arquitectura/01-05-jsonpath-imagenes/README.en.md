# 01-05 · Image inventory

## Context
`kubectl get -o json` returns the whole object. With **jsonpath** (or `-o custom-columns`) you extract only the fields you care about, then chain `sort` and `uniq` from the shell.

## Situation
Audit wants to know which images are running in namespace `c0105`.

## What you need to achieve
- A file `~/.k8slab/work/01-05/images.txt`.
- With the image of **every container** in the `c0105` pods (not just the first one of each pod).
- **One per line, sorted alphabetically and without duplicates.**

## Where to work
`kubectl -n c0105 get pods -o jsonpath=…` and shell tools (`tr`, `sort -u`).
