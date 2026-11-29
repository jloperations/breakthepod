# 00-05 · The image that weighs too much

## Context
Every Dockerfile instruction adds a layer to the image, and layers weigh even if you delete the files later. A big image takes longer to push, pull and start on every node. A small base and not dragging along unnecessary things fixes it.

## Situation
The image `lab/bloated:1` only contains an `app.txt` of a few bytes, but it is huge and painful to push to the registry.

## What you need to achieve
- Rebuild `localhost:5001/lab/bloated:1` so it weighs **less than 15 MB**.
- The container must still print `hola`.

## Where to work
The Dockerfile is in `~/.k8slab/work/00-05`. Check sizes with `docker images` and layers with `docker history`.
