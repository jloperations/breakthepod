# 04-05 · Only the authorised get in

## Context
By default in Kubernetes **any pod can talk to any other**. A **NetworkPolicy** restricts that: as soon as a pod is selected by a policy, only the traffic that policy lists is allowed. A policy with an empty selector (`podSelector: {}`) and no rules means "deny everything by default".

## Situation
In `c0405` service `web` accepts traffic from anyone. Security wants it closed.

## What you need to achieve
- **Deny by default** all ingress traffic in the namespace.
- Allow traffic to `web` on **port 80** **only from pods labelled `role=allowed`**.
- Check: `client-ok` (with `role=allowed`) reaches `web` and `client-bad` is blocked.

## Where to work
`kubectl -n c0405 …`. Test with `kubectl exec client-ok -n c0405 -- wget -qO- -T3 http://web` and the same with `client-bad`.
