## Pista 1
`COPY . /app` copia TODO el contexto de build.
## Pista 2
Mira qué hay en `~/.k8slab/work/00-05` y cómo excluirlo del contexto (`.dockerignore`).
## Pista 3
`echo big.bin > ~/.k8slab/work/00-05/.dockerignore` y `docker build -t localhost:5001/lab/bloated:1 ~/.k8slab/work/00-05`.
