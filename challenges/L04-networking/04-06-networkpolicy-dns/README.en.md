# 04-06 · Egress denied: not even DNS

## Context
NetworkPolicies can also restrict **outgoing** traffic (egress). An app that calls another service by name needs, before connecting, to query another cluster component: if that step is not allowed, it fails even if the final destination is.

## Situation
**14:30** — After hardening namespace `c0406` with an egress policy, pod `app` can no longer talk to `web` by name (`wget http://web`).

## What you need to achieve
- `app` must resolve names again and reach `web` on port 80.
- Policy `deny-egress` **must stay**: allow only what is strictly needed for `app` to reach `web`.

## Where to work
`kubectl -n c0406 get networkpolicy deny-egress -o yaml` and test from `app` with `kubectl exec`.
