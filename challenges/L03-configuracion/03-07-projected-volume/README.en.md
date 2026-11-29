# 03-07 · One directory, two sources

## Context
Mounting a ConfigMap and a Secret at two different paths is the normal thing. A **projected** volume combines them: several sources (ConfigMap, Secret, ServiceAccount token…) appear together under a single directory.

## Situation
The app expects to find all its configuration and its credential in a single folder.

## What you need to achieve
In `c0307` the ConfigMap `cfg` and Secret `sec` already exist. Create a pod `bundle` (`busybox:1.37`, command `sleep 3600`) that:
- Uses a **projected** volume with both.
- Mounts them together at **`/etc/all`**.
- Listing `/etc/all` must show files `a` and `b`.

## Where to work
`kubectl -n c0307 …`. Look at `kubectl -n c0307 get cm cfg sec -o yaml` to see their keys.
