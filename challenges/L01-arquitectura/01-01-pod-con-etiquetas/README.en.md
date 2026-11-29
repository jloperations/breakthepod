# 01-01 · First pod with labels

## Context
A **pod** is the smallest unit in Kubernetes: it wraps one or more containers. A **namespace** is a logical folder that groups resources. **Labels** are `key=value` pairs attached to resources to identify them; Services and Deployments use them to find "their" pods.

## Situation
The platform team wants the frontend to live in its own space, properly labelled.

## What you need to achieve
- A namespace named `shop`.
- Inside it, a pod named `web` with image `nginx:1.27-alpine`.
- With labels `app=web` and `tier=frontend`.
- In `Running` state.

## Where to work
With `kubectl`. `kubectl run` and `kubectl get pod -n shop --show-labels` will help.
