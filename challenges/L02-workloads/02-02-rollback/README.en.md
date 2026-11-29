# 02-02 · Broken deploy: roll it back

## Context
Every change to a Deployment template creates a **revision**, and Kubernetes keeps the previous ones. That lets you recover a known state without rebuilding it by hand. See them with `kubectl rollout history`.

## Situation
**17:02** — A new version of `web` was deployed in `c0202` and since then the service only has half its capacity. The rollout never finishes.

## What you need to achieve
- Recover the service by **rolling back to the previous revision** (not redoing the deploy by hand).
- **2 available replicas** and no leftover pods.

## Where to work
`kubectl -n c0202 rollout …` and `kubectl -n c0202 get pods`.
