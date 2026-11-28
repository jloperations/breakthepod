# 01-03 · El pod que no deja de reiniciarse

## Contexto
Kubernetes vigila los contenedores y decide qué hacer cuando uno termina. Un **pod** está pensado para procesos que viven mucho tiempo, pero también existen formas de lanzar trabajos puntuales que deben ejecutarse y acabar.

## Situación
**09:40** — En `lab-0103`, el pod `migrate` ejecuta una migración puntual de base de datos. La migración termina bien (código de salida 0, lo confirman los logs), pero el pod acumula reinicios. Nadie quiere que la migración se ejecute más de una vez.

## Qué tienes que conseguir
- Que el pod `migrate` ejecute su trabajo **una sola vez**.
- Que acabe en fase `Succeeded`.
- Sin cambiar el comando del contenedor.

## Dónde trabajar
`kubectl -n lab-0103 …`. Los campos de un pod existente casi no se pueden editar: puede que tengas que recrearlo.
