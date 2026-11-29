# 01-02 · The service is not responding

## Context
A **Service** gives a stable address to a set of pods and balances traffic across them. The actual list of targets it points to is called *endpoints*.

## Situation
**03:12** — The alert fires. Requests to service `api` in namespace `lab-0102` fail with *connection refused*. The pods of deployment `api` show `Running` and `Ready`, so the application itself seems fine.

## What you need to achieve
- Service `api` must balance traffic to the pods again.
- **Without modifying the deployment or its pods.** The fix has to be somewhere else.

## Where to work
`kubectl -n lab-0102 …`. Look at what the service sees (`get svc`, `get endpoints`) and what is behind it (`get pods --show-labels`).
