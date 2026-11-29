# 01-03 · The pod that keeps restarting

## Context
Kubernetes watches containers and decides what to do when one exits. A **pod** is meant for long-lived processes, but there are also ways to run one-off jobs that must execute and finish.

## Situation
**09:40** — In `lab-0103`, pod `migrate` runs a one-off database migration. The migration finishes fine (exit code 0, the logs confirm it), but the pod keeps accumulating restarts. Nobody wants the migration to run more than once.

## What you need to achieve
- Pod `migrate` must run its job **only once**.
- It must end in phase `Succeeded`.
- Without changing the container command.

## Where to work
`kubectl -n lab-0103 …`. Almost no fields of an existing pod can be edited: you may have to recreate it.
