# 00-01 · Un contenedor con límites

## Contexto
Por defecto un contenedor puede usar toda la memoria y CPU de la máquina. Si una app se descontrola, tumba al resto. Linux lo evita con los **cgroups**, y Docker te deja fijar los límites al crear el contenedor.

## Situación
Necesitas lanzar un contenedor de pruebas que, pase lo que pase, no pueda pasarse de recursos.

## Qué tienes que conseguir
- Un contenedor llamado `lab00-limits`, corriendo en segundo plano.
- Con la imagen `busybox:1.37`, ejecutando `sleep 3600`.
- Con un tope de **64 MiB** de memoria.
- Con un tope de **0,5 CPU** (medio núcleo).

## Dónde trabajar
Tu terminal, con el comando `docker`. No hace falta Kubernetes.
