# 00-02 · An image that runs as root

## Context
If a container process runs as **root** and someone exploits it, they have more room to do damage. Good practice is for the image to declare a regular user with the Dockerfile `USER` instruction.

## Situation
Security reviewed the Dockerfile for this challenge and rejected it: the container starts as root.

## What you need to achieve
- Change the Dockerfile so the process runs as a **non-root** user.
- Build the image `localhost:5001/lab/hello:1` with it.
- Push it to the local registry (`localhost:5001`).

## Where to work
The Dockerfile is in `~/.k8slab/work/00-02`. Use `docker build` and `docker push`.
