# 01-02 · El servicio no responde

## Contexto
Un **Service** da una dirección estable a un conjunto de pods y reparte el tráfico entre ellos. La lista real de destinos a los que apunta se llama *endpoints*.

## Situación
**03:12** — Salta la alerta. Las peticiones al servicio `api` del namespace `lab-0102` fallan con *connection refused*. Los pods del deployment `api` aparecen `Running` y `Ready`, así que la aplicación en sí parece estar bien.

## Qué tienes que conseguir
- Que el servicio `api` vuelva a repartir tráfico a los pods.
- **Sin modificar el deployment ni sus pods.** El arreglo debe estar en otro sitio.

## Dónde trabajar
`kubectl -n lab-0102 …`. Mira qué ve el servicio (`get svc`, `get endpoints`) y qué hay detrás (`get pods --show-labels`).
