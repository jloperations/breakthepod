# 03-05 · Frozen configuration

## Context
An accidental change to a ConfigMap can break many pods at once. If you mark it **immutable** (`immutable: true`), Kubernetes rejects any change to its data; to change it you delete and recreate it. It also reduces load on the API server.

## Situation
A set of feature flags must not change by mistake.

## What you need to achieve
In `c0305`, a ConfigMap `flags` with `NEW_UI=true` marked as **immutable**.

## Where to work
`kubectl -n c0305 …`. `immutable` cannot be added with `kubectl create configmap`, you need a YAML.
