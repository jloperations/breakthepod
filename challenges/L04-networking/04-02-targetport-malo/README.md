# 04-02 · El servicio rechaza conexiones

## Contexto
Para que una petición llegue a una app deben coincidir varias piezas: el Service, sus endpoints y el puerto en el que escucha realmente el contenedor. Que los pods estén `Ready` y el Service tenga endpoints no garantiza que el tráfico llegue a donde debe.

## Situación
**03:12** — Las peticiones al servicio `web` de `c0402` fallan con *connection refused*, aunque los pods están `Ready` y el Service tiene endpoints.

## Qué tienes que conseguir
- Que `http://web` vuelva a devolver la página de nginx.
- **Sin tocar el deployment.**

## Dónde trabajar
`kubectl -n c0402 …`. Hay un pod `client` para probar:
`kubectl exec client -n c0402 -- wget -qO- -T3 http://web`
