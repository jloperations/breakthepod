# 04-01 · Exponer fuera del clúster

## Contexto
Un Service por defecto (`ClusterIP`) solo es alcanzable desde dentro del clúster. Un Service **NodePort** abre además un puerto (rango 30000-32767) en **todos los nodos**, y reenvía ese tráfico a los pods. Es la forma más simple de exponer algo hacia fuera.

## Situación
El deployment `web` de `c0401` funciona, pero solo se puede usar desde dentro.

## Qué tienes que conseguir
- Un Service llamado `web` en `c0401` de tipo **NodePort**.
- Que publique el **puerto 80** en el **nodePort 30080**.
- Que tenga los 2 pods del deployment como destinos listos.

## Dónde trabajar
`kubectl -n c0401 …`. `kubectl expose` no deja elegir el nodePort: edita el YAML generado.
