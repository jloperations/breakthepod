# 01-04 · One context per environment

## Context
`kubectl` reads its configuration from `~/.kube/config`. A **context** joins three things: a cluster, a user and (optionally) a default namespace. With contexts you switch environments without repeating `-n` on every command.

## Situation
You work every day in namespace `dev` and you are sick of typing `-n dev`.

## What you need to achieve
- A context named `lab-dev`.
- Pointing to cluster `kind-k8slab` and using user `kind-k8slab`.
- With default namespace `dev`.
- **Without changing the current context** (do not use `use-context`).

## Where to work
`kubectl config …`. Look at `kubectl config get-contexts` and `kubectl config set-context --help`.
