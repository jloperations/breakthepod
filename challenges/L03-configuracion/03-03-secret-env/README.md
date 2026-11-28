# 03-03 · Credenciales en un Secret

## Contexto
Un **Secret** es como un ConfigMap pero pensado para datos sensibles (contraseñas, tokens). Un pod puede tomar un valor concreto del Secret como variable de entorno con `secretKeyRef`, de modo que el valor **nunca aparece escrito en el manifiesto del pod**.

## Situación
Una app cliente necesita usuario y contraseña de base de datos, y no queremos que vayan en claro dentro del YAML del pod.

## Qué tienes que conseguir
En `c0303`:
- Un Secret `db-cred` con `user=admin` y `password=Sup3rS3cret`.
- Un pod `client` (`busybox:1.37`, comando `sleep 3600`) con las variables `DB_USER` y `DB_PASSWORD` **tomadas del Secret** con `secretKeyRef`.
- Dentro del contenedor, `DB_PASSWORD` debe valer `Sup3rS3cret`.

## Dónde trabajar
`kubectl -n c0303 create secret generic …` y un YAML para el pod.
