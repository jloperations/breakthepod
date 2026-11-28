# 02-04 · Un agente en cada nodo

## Contexto
Un **DaemonSet** garantiza que corra una copia de un pod en cada nodo (agentes de logs, monitorización, red…). Pero el nodo del plano de control suele llevar una **taint** que repele los pods normales, así que para llegar a él hay que declarar una **toleration**.

## Situación
Quieres un agente en absolutamente todos los nodos del clúster.

## Qué tienes que conseguir
- Un DaemonSet `agent` en `c0204` (`busybox:1.37`, comando `sleep 3600`).
- Que se planifique en **todos los nodos**, incluido el control-plane.
- Con todos los pods listos.

## Dónde trabajar
`kubectl -n c0204 …` y `kubectl get nodes` / `kubectl describe node <nodo>` para ver las taints.
