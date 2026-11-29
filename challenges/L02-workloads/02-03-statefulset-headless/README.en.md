# 02-03 · A database with identity

## Context
A Deployment creates interchangeable pods with random names. A clustered database needs the opposite: each replica with a **stable name** (`db-0`, `db-1`…) that can be reached individually. That is what a **StatefulSet** is for, together with a **headless Service** (no IP of its own, `clusterIP: None`) that publishes a DNS name per pod.

## Situation
You need a group of 3 replicas with stable network identities.

## What you need to achieve
In namespace `c0203`:
- A **headless Service** named `db`.
- A **StatefulSet** `db` with 3 replicas (`busybox:1.37`, command `sleep 3600`) governed by that service.
- Pods named `db-0`, `db-1` and `db-2`, all ready.

## Where to work
`kubectl -n c0203 …`. There is no `kubectl create statefulset`: start from a YAML and look at `kubectl explain sts.spec`.
