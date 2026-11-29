## Hint 1
`COPY . /app` copies the WHOLE build context.
## Hint 2
Look at what is in `~/.k8slab/work/00-05` and how to exclude it from the context (`.dockerignore`).
## Hint 3
`echo big.bin > ~/.k8slab/work/00-05/.dockerignore` and `docker build -t localhost:5001/lab/bloated:1 ~/.k8slab/work/00-05`.
