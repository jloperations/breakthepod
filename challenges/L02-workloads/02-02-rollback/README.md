# 02-02 · Despliegue roto: vuelve atrás

## Contexto
Cada cambio al template de un Deployment crea una **revisión**, y Kubernetes guarda las anteriores. Eso permite recuperar un estado conocido sin tener que reconstruirlo a mano. Se ve con `kubectl rollout history`.

## Situación
**17:02** — Se ha desplegado una nueva versión de `web` en `c0202` y desde entonces el servicio solo tiene la mitad de capacidad. El rollout no termina.

## Qué tienes que conseguir
- Recuperar el servicio **volviendo a la revisión anterior** (no rehaciendo el despliegue a mano).
- Que queden **2 réplicas disponibles** y ningún pod sobrante.

## Dónde trabajar
`kubectl -n c0202 rollout …` y `kubectl -n c0202 get pods`.
