# 00-06 · Del compilador a producción

## Contexto
Para compilar un programa en Go necesitas la toolchain completa (cientos de MB), pero para ejecutarlo solo hace falta el binario. Un **build multi-stage** usa varias instrucciones `FROM`: compilas en una etapa y copias solo el resultado a una imagen final mínima.

## Situación
`lab/gohello:1` se construye y se publica con todo el compilador dentro. Pesa cientos de MB para imprimir una línea.

## Qué tienes que conseguir
- Reescribir el Dockerfile con **dos etapas** (compilar y ejecutar).
- Que `localhost:5001/lab/gohello:1` pese **menos de 30 MB**.
- Que siga imprimiendo `hola desde go`.

## Dónde trabajar
El Dockerfile y el código están en `~/.k8slab/work/00-06`.
