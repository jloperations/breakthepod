# 01-08 · Pod stuck at startup

## Context
A pod can be created and still not start. In `kubectl describe pod`, the *Events* section explains what Kubernetes is trying to do and what is failing. It is the first place to look when a pod never reaches `Running`.

## Situation
**08:15** — After a deploy, pod `frontend` in `c0108` has not started for minutes and `kubectl get pods` does not show it as `Running`.

## What you need to achieve
- Pod `frontend` must end up `Running`.
- Using image `nginx:1.27-alpine`.

## Where to work
`kubectl -n c0108 get pods`, `describe pod` and `get events`. If you need to change the image, use `kubectl set image` or recreate the pod.
