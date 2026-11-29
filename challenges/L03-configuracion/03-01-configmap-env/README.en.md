# 03-01 · Configuration through variables

## Context
An image should not carry its configuration "inside". A **ConfigMap** stores key/value pairs outside the pod, and the pod can receive them as **environment variables**. You can bring in one specific key (`env.valueFrom`) or **all of them at once** (`envFrom`).

## Situation
You want an app to read its log level and region without touching the image.

## What you need to achieve
In `c0301`:
- A ConfigMap `app-config` with `LOG_LEVEL=debug` and `REGION=eu-west-1`.
- A pod `app` (`busybox:1.37`, command `sleep 3600`) that receives **all** the ConfigMap keys as environment variables using a single block.
- Inside the container, `LOG_LEVEL` must be `debug`.

## Where to work
`kubectl -n c0301 …`. To check it: `kubectl -n c0301 exec app -- env`.
