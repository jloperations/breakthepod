# 03-02 · Configuration error creating the container

## Context
Before starting a container, Kubernetes has to prepare everything the pod declares it needs. If any of it is not ready, the pod sits in an error state that shows in `kubectl get pods` and is explained in `kubectl describe pod`.

## Situation
**10:05** — Pod `web` in `c0302` does not start: `kubectl get pods` shows a configuration error. The pod definition is correct.

## What you need to achieve
- `web` must end up `Running`.
- **Without modifying the pod definition.**

## Where to work
`kubectl -n c0302 get pods`, `describe pod web` and `get events`.
