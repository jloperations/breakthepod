# 03-05 · Configuración congelada

## Contexto
Un cambio accidental en un ConfigMap puede romper muchos pods a la vez. Si lo marcas como **inmutable** (`immutable: true`), Kubernetes rechaza cualquier modificación de sus datos; para cambiarlo hay que borrarlo y crearlo de nuevo. Además reduce la carga sobre el API server.

## Situación
Un conjunto de feature flags no debe cambiar por error.

## Qué tienes que conseguir
En `c0305`, un ConfigMap `flags` con `NEW_UI=true` marcado como **inmutable**.

## Dónde trabajar
`kubectl -n c0305 …`. `immutable` no se puede añadir con `kubectl create configmap`, necesitas un YAML.
