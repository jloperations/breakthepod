# 04-02 · The service refuses connections

## Context
For a request to reach an app several pieces must line up: the Service, its endpoints and the port the container actually listens on. Pods being `Ready` and the Service having endpoints does not guarantee traffic gets where it should.

## Situation
**03:12** — Requests to service `web` in `c0402` fail with *connection refused*, even though the pods are `Ready` and the Service has endpoints.

## What you need to achieve
- `http://web` must return the nginx page again.
- **Without touching the deployment.**

## Where to work
`kubectl -n c0402 …`. There is a `client` pod to test with:
`kubectl exec client -n c0402 -- wget -qO- -T3 http://web`
