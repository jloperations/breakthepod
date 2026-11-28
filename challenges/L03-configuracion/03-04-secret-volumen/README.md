# 03-04 · Clave privada solo lectura

## Contexto
Los Secrets también se pueden montar como **ficheros** dentro del contenedor (un fichero por clave). Es lo habitual para claves y certificados. Los permisos de esos ficheros se controlan con `defaultMode`, que se escribe en octal (`0400` = solo el propietario puede leer).

## Situación
Una clave privada no debería ser legible por otros procesos del contenedor.

## Qué tienes que conseguir
En `c0304`:
- Un Secret `tls-key` con la clave `key.pem` (con cualquier contenido).
- Un pod `signer` (`busybox:1.37`, comando `sleep 3600`) que lo monte en **`/etc/keys`**.
- Con permisos **0400** en los ficheros montados.

## Dónde trabajar
`kubectl -n c0304 …`. Comprueba con `kubectl -n c0304 exec signer -- ls -l /etc/keys`. Ojo: en YAML `0400` octal se escribe `0400` pero en JSON es `256`.
