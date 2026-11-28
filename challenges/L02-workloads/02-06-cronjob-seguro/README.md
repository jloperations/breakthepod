# 02-06 · Tarea programada sin solapes

## Contexto
Un **CronJob** lanza Jobs según un horario con sintaxis cron (`* * * * *` = cada minuto). Si una ejecución tarda más que el intervalo, por defecto se solapan; `concurrencyPolicy` controla ese comportamiento. Además, cada ejecución deja un Job en el historial y conviene limitar cuántos.

## Situación
Un informe periódico no debe lanzarse dos veces a la vez ni llenar el clúster de Jobs antiguos.

## Qué tienes que conseguir
En `c0206`, un CronJob llamado `report` (`busybox:1.37`, comando `date`) que:
- Se ejecute **cada minuto**.
- **No lance** una nueva ejecución si la anterior sigue en marcha.
- Conserve solo **1** Job completado y **1** fallido en el historial.

## Dónde trabajar
`kubectl -n c0206 …`. Mira `kubectl explain cronjob.spec`.
