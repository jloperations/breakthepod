# 02-01 · Despliegue sin cortes

## Contexto
Cuando cambias la imagen de un Deployment, Kubernetes la sustituye pod a pod (**rolling update**). Dos parámetros de la estrategia controlan el ritmo: cuántos pods pueden faltar durante el cambio (`maxUnavailable`) y cuántos pods extra se pueden crear temporalmente (`maxSurge`).

## Situación
El deployment `web` de `c0201` corre `nginx:1.26-alpine` con 3 réplicas. Hay que subirlo a la 1.27 sin que los usuarios noten ni un instante de capacidad reducida.

## Qué tienes que conseguir
- Que `web` use `nginx:1.27-alpine`.
- Estrategia `RollingUpdate` con **ningún pod no disponible** en ningún momento (`maxUnavailable=0`).
- Con **como máximo 1 pod extra** durante la transición (`maxSurge=1`).
- Al terminar, las 3 réplicas actualizadas y disponibles.

## Dónde trabajar
`kubectl -n c0201 …`. Mira `kubectl explain deploy.spec.strategy` y `kubectl rollout status`.
