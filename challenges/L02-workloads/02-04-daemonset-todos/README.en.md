# 02-04 · An agent on every node

## Context
A **DaemonSet** guarantees a copy of a pod runs on every node (log, monitoring, network agents…). But the control-plane node usually carries a **taint** that repels regular pods, so to reach it you must declare a **toleration**.

## Situation
You want an agent on absolutely every node of the cluster.

## What you need to achieve
- A DaemonSet `agent` in `c0204` (`busybox:1.37`, command `sleep 3600`).
- Scheduled on **all nodes**, control-plane included.
- With all pods ready.

## Where to work
`kubectl -n c0204 …` and `kubectl get nodes` / `kubectl describe node <node>` to see the taints.
