# 02-03 · Base de datos con identidad

## Contexto
Un Deployment crea pods intercambiables con nombres aleatorios. Una base de datos en clúster necesita lo contrario: que cada réplica tenga un **nombre estable** (`db-0`, `db-1`…) y se pueda localizar individualmente. Para eso existe el **StatefulSet**, que va acompañado de un **Service headless** (sin IP propia, con `clusterIP: None`) que publica un nombre DNS por cada pod.

## Situación
Necesitas un grupo de 3 réplicas con identidades de red estables.

## Qué tienes que conseguir
En el namespace `c0203`:
- Un **Service headless** llamado `db`.
- Un **StatefulSet** `db` con 3 réplicas (`busybox:1.37`, comando `sleep 3600`) gobernado por ese servicio.
- Pods llamados `db-0`, `db-1` y `db-2`, todos listos.

## Dónde trabajar
`kubectl -n c0203 …`. No hay `kubectl create statefulset`: parte de un YAML y mira `kubectl explain sts.spec`.
