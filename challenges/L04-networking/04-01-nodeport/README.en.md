# 04-01 · Exposing outside the cluster

## Context
A default Service (`ClusterIP`) is only reachable from inside the cluster. A **NodePort** Service also opens a port (range 30000-32767) on **every node** and forwards that traffic to the pods. It is the simplest way to expose something to the outside.

## Situation
Deployment `web` in `c0401` works, but it can only be used from inside.

## What you need to achieve
- A Service named `web` in `c0401` of type **NodePort**.
- Publishing **port 80** on **nodePort 30080**.
- With the deployment's 2 pods as ready targets.

## Where to work
`kubectl -n c0401 …`. `kubectl expose` does not let you pick the nodePort: edit the generated YAML.
