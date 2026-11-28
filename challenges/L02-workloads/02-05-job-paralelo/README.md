# 02-05 · Procesar un lote en paralelo

## Contexto
Un **Job** ejecuta pods hasta que terminan bien. Con `completions` indicas cuántas ejecuciones correctas necesitas, con `parallelism` cuántas pueden correr a la vez, y con `backoffLimit` cuántos reintentos permites ante fallos.

## Situación
Hay un lote de 6 tareas pequeñas que quieres procesar sin saturar el clúster.

## Qué tienes que conseguir
En `c0205`, un Job llamado `batch` (`busybox:1.37`, `sh -c 'sleep 2'`) con:
- **6 tareas** completadas en total.
- **2 en paralelo** como máximo.
- **1 reintento** ante fallos.
- Al final, las 6 tareas completadas con éxito.

## Dónde trabajar
`kubectl -n c0205 …`. `kubectl create job --dry-run=client -o yaml` te da una plantilla para editar.
