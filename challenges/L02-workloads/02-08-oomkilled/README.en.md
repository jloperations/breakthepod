# 02-08 · The container that gets killed

## Context
`kubectl describe pod` shows each container's last state: why it exited and with which code. A container that restarts endlessly ends up in `CrashLoopBackOff`; the specific reason for each crash is there, not in the state name.

## Situation
**04:47** — Deployment `hungry` in `c0208` is in `CrashLoopBackOff` and its container's last state shows it was terminated by the system, not by the application.

## What you need to achieve
- Deployment `hungry` must be **stable, with 1 available replica**.
- **Without modifying the container command**: the app code is correct.

## Where to work
`kubectl -n c0208 describe pod` (look at *Last State* and *Reason*) and `kubectl -n c0208 get deploy hungry -o yaml`.
