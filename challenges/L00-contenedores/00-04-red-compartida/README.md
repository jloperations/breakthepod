# 00-04 · Dos contenedores, una red

## Contexto
Cada contenedor tiene su propia red aislada (su *network namespace*). Docker permite que un contenedor **reutilice la red de otro**: entonces comparten IP y `localhost`. Es justo lo que hace un Pod en Kubernetes con sus contenedores.

## Situación
Ya existe un contenedor `lab00-web` con nginx. Quieres una "sonda" que lo consulte por `localhost`, como si fueran del mismo pod.

## Qué tienes que conseguir
- Un contenedor `lab00-probe` (imagen `busybox:1.37`, comando `sleep 3600`) en ejecución.
- Que comparta la red de `lab00-web`.
- Que `wget -qO- localhost`, ejecutado dentro de `lab00-probe`, devuelva la página de nginx.

## Dónde trabajar
Tu terminal, con `docker run` y `docker exec`.
