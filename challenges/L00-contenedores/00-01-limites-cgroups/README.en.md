# 00-01 · A container with limits

## Context
By default a container can use all the memory and CPU of the machine. If an app goes wild, it takes the rest down with it. Linux prevents this with **cgroups**, and Docker lets you set the limits when you create the container.

## Situation
You need to launch a test container that can never exceed its resources, no matter what.

## What you need to achieve
- A container named `lab00-limits`, running in the background.
- Using the `busybox:1.37` image, running `sleep 3600`.
- Capped at **64 MiB** of memory.
- Capped at **0.5 CPU** (half a core).

## Where to work
Your terminal, with the `docker` command. No Kubernetes needed.
