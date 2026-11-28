# 04-06 · Egress denegado: ni DNS

## Contexto
Las NetworkPolicy pueden restringir también el tráfico de **salida** (egress). Una app que llama a otro servicio por nombre necesita, antes de conectarse, hacer una consulta a otro componente del clúster: si ese paso no está permitido, falla aunque el destino final sí lo esté.

## Situación
**14:30** — Tras endurecer el namespace `c0406` con una política de egress, el pod `app` ya no puede hablar con `web` usando su nombre (`wget http://web`).

## Qué tienes que conseguir
- Que `app` vuelva a resolver nombres y llegar a `web` por el puerto 80.
- La política `deny-egress` **debe mantenerse**: permite solo lo imprescindible para que `app` llegue a `web`.

## Dónde trabajar
`kubectl -n c0406 get networkpolicy deny-egress -o yaml` y prueba desde `app` con `kubectl exec`.
