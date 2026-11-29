# 00-06 · From compiler to production

## Context
To compile a Go program you need the full toolchain (hundreds of MB), but to run it you only need the binary. A **multi-stage build** uses several `FROM` instructions: you compile in one stage and copy only the result into a minimal final image.

## Situation
`lab/gohello:1` is built and published with the whole compiler inside. It weighs hundreds of MB to print one line.

## What you need to achieve
- Rewrite the Dockerfile with **two stages** (build and run).
- `localhost:5001/lab/gohello:1` must weigh **less than 30 MB**.
- It must still print `hola desde go`.

## Where to work
The Dockerfile and the code are in `~/.k8slab/work/00-06`.
