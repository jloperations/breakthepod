# 01-05 · Inventario de imágenes

## Contexto
`kubectl get -o json` devuelve todo el objeto. Con **jsonpath** (o `-o custom-columns`) extraes solo los campos que te interesan, y luego puedes encadenar con `sort` y `uniq` del shell.

## Situación
Auditoría pide saber qué imágenes se están ejecutando en el namespace `c0105`.

## Qué tienes que conseguir
- Un fichero `~/.k8slab/work/01-05/images.txt`.
- Con la imagen de **todos los contenedores** de los pods de `c0105` (no solo el primero de cada pod).
- **Una por línea, ordenadas alfabéticamente y sin duplicados.**

## Dónde trabajar
`kubectl -n c0105 get pods -o jsonpath=…` y herramientas de shell (`tr`, `sort -u`).
