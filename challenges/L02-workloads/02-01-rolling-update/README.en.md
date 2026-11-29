# 02-01 · Zero-downtime deploy

## Context
When you change a Deployment's image, Kubernetes replaces it pod by pod (**rolling update**). Two strategy parameters control the pace: how many pods may be missing during the change (`maxUnavailable`) and how many extra pods may be created temporarily (`maxSurge`).

## Situation
Deployment `web` in `c0201` runs `nginx:1.26-alpine` with 3 replicas. It must move to 1.27 without users noticing even a moment of reduced capacity.

## What you need to achieve
- `web` must use `nginx:1.27-alpine`.
- `RollingUpdate` strategy with **no unavailable pod** at any time (`maxUnavailable=0`).
- With **at most 1 extra pod** during the transition (`maxSurge=1`).
- When done, all 3 replicas updated and available.

## Where to work
`kubectl -n c0201 …`. Look at `kubectl explain deploy.spec.strategy` and `kubectl rollout status`.
