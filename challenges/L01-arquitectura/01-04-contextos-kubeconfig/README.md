# 01-04 · Un contexto por entorno

## Contexto
`kubectl` lee su configuración de `~/.kube/config`. Un **contexto** junta tres cosas: un clúster, un usuario y (opcionalmente) un namespace por defecto. Con contextos puedes cambiar de entorno sin repetir `-n` en cada comando.

## Situación
Trabajas a diario en el namespace `dev` y estás harto de escribir `-n dev`.

## Qué tienes que conseguir
- Un contexto llamado `lab-dev`.
- Que apunte al clúster `kind-k8slab` y use el usuario `kind-k8slab`.
- Con namespace por defecto `dev`.
- **Sin cambiar el contexto actual** (no uses `use-context`).

## Dónde trabajar
`kubectl config …`. Mira `kubectl config get-contexts` y `kubectl config set-context --help`.
