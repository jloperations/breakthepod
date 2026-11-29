# 04-07 · Traffic splitting with Gateway API

## Context
**Gateway API** is the modern way to expose HTTP in Kubernetes. A **Gateway** is the entry point and an **HTTPRoute** defines routing rules to Services. Each target (`backendRef`) can carry a `weight`, used to split traffic by percentage, for example in a canary deploy.

## Situation
`v2` of `web` is out and you want to try it with little traffic. In `c0407` Gateway `gw` (class `cilium`) and Services `web-v1` and `web-v2` already exist.

## What you need to achieve
- An `HTTPRoute` named `split` attached to Gateway `gw`.
- Sending **80%** of traffic to `web-v1` and **20%** to `web-v2` (port 80).
- The Gateway must mark it **accepted** (`Accepted=True`).

## Where to work
`kubectl -n c0407 …`. Look at `kubectl explain httproute.spec.rules.backendRefs`.
