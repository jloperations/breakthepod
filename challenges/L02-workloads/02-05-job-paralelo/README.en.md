# 02-05 · Processing a batch in parallel

## Context
A **Job** runs pods until they finish successfully. `completions` sets how many successful runs you need, `parallelism` how many may run at once, and `backoffLimit` how many retries you allow on failure.

## Situation
There is a batch of 6 small tasks you want to process without swamping the cluster.

## What you need to achieve
In `c0205`, a Job named `batch` (`busybox:1.37`, `sh -c 'sleep 2'`) with:
- **6 tasks** completed in total.
- **2 in parallel** at most.
- **1 retry** on failure.
- In the end, all 6 tasks completed successfully.

## Where to work
`kubectl -n c0205 …`. `kubectl create job --dry-run=client -o yaml` gives you a template to edit.
