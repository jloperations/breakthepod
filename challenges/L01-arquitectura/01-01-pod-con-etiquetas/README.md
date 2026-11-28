# 01-01 · Primer pod con etiquetas

## Contexto
Un **pod** es la unidad mínima de Kubernetes: envuelve uno o más contenedores. Un **namespace** es una carpeta lógica que agrupa recursos. Las **etiquetas** (labels) son pares `clave=valor` que se pegan a los recursos para identificarlos; los Services y Deployments las usan para encontrar "sus" pods.

## Situación
El equipo de plataforma quiere que el frontend viva en su propio espacio, bien etiquetado.

## Qué tienes que conseguir
- Un namespace llamado `shop`.
- Dentro, un pod llamado `web` con la imagen `nginx:1.27-alpine`.
- Con las etiquetas `app=web` y `tier=frontend`.
- En estado `Running`.

## Dónde trabajar
Con `kubectl`. Te servirá `kubectl run` y `kubectl get pod -n shop --show-labels`.
