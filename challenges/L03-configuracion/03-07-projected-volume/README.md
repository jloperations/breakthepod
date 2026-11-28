# 03-07 · Un solo directorio, dos fuentes

## Contexto
Montar un ConfigMap y un Secret en dos rutas distintas es lo normal. Un volumen **projected** los combina: varias fuentes (ConfigMap, Secret, token de ServiceAccount…) aparecen juntas bajo un único directorio.

## Situación
La app espera encontrar toda su configuración y su credencial en una sola carpeta.

## Qué tienes que conseguir
En `c0307` ya existen el ConfigMap `cfg` y el Secret `sec`. Crea un pod `bundle` (`busybox:1.37`, comando `sleep 3600`) que:
- Use un volumen de tipo **projected** con ambos.
- Los monte juntos en **`/etc/all`**.
- Al listar `/etc/all` deben verse los ficheros `a` y `b`.

## Dónde trabajar
`kubectl -n c0307 …`. Mira `kubectl -n c0307 get cm cfg sec -o yaml` para ver sus claves.
