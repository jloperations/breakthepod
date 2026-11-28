# 04-07 · Reparto de tráfico con Gateway API

## Contexto
**Gateway API** es la forma moderna de exponer HTTP en Kubernetes. Un **Gateway** es el punto de entrada y un **HTTPRoute** define las reglas de enrutado hacia los Services. Cada destino (`backendRef`) puede llevar un `weight`, que sirve para repartir el tráfico en porcentajes, por ejemplo en un despliegue canary.

## Situación
Sale la `v2` de `web` y quieres probarla con poco tráfico. En `c0407` ya existen el Gateway `gw` (clase `cilium`) y los Services `web-v1` y `web-v2`.

## Qué tienes que conseguir
- Un `HTTPRoute` llamado `split` asociado al Gateway `gw`.
- Que envíe **80 %** del tráfico a `web-v1` y **20 %** a `web-v2` (puerto 80).
- Que el Gateway lo marque como **aceptado** (`Accepted=True`).

## Dónde trabajar
`kubectl -n c0407 …`. Mira `kubectl explain httproute.spec.rules.backendRefs`.
