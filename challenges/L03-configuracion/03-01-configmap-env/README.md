# 03-01 · Configuración por variables

## Contexto
Una imagen no debería llevar su configuración "dentro". Un **ConfigMap** guarda pares clave/valor fuera del pod, y el pod puede recibirlos como **variables de entorno**. Se puede traer una clave concreta (`env.valueFrom`) o **todas de golpe** (`envFrom`).

## Situación
Quieres que una app lea su nivel de log y su región sin tocar la imagen.

## Qué tienes que conseguir
En `c0301`:
- Un ConfigMap `app-config` con `LOG_LEVEL=debug` y `REGION=eu-west-1`.
- Un pod `app` (`busybox:1.37`, comando `sleep 3600`) que reciba **todas** las claves del ConfigMap como variables de entorno usando un solo bloque.
- Dentro del contenedor, `LOG_LEVEL` debe valer `debug`.

## Dónde trabajar
`kubectl -n c0301 …`. Para comprobarlo: `kubectl -n c0301 exec app -- env`.
