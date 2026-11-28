# 02-07 · El pod que no pasa de Init

## Contexto
Un pod puede tener **init containers**: contenedores que deben terminar bien, en orden, antes de que arranquen los principales. Mientras no acaben, el pod muestra `Init:0/1` (0 de 1 completados) y nada más arranca.

## Situación
**11:20** — El pod `app` de `c0207` lleva tiempo en `Init:0/1`. Su contenedor de inicialización espera a que sus dependencias estén disponibles.

## Qué tienes que conseguir
- Que `app` llegue a `Running`.
- **Sin tocar el pod `app`**: el problema está en lo que él espera, no en él.

## Dónde trabajar
`kubectl -n c0207 …`. Mira los logs del init container: `kubectl logs app -c <nombre-del-init>`.
