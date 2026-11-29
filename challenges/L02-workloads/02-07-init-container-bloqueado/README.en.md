# 02-07 · The pod stuck in Init

## Context
A pod can have **init containers**: containers that must finish successfully, in order, before the main ones start. Until they do, the pod shows `Init:0/1` (0 of 1 completed) and nothing else starts.

## Situation
**11:20** — Pod `app` in `c0207` has been in `Init:0/1` for a while. Its init container is waiting for its dependencies to be available.

## What you need to achieve
- `app` must reach `Running`.
- **Without touching pod `app`**: the problem is in what it is waiting for, not in it.

## Where to work
`kubectl -n c0207 …`. Look at the init container logs: `kubectl logs app -c <init-name>`.
