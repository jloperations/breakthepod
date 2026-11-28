# 03-06 · El pod que sabe quién es

## Contexto
La **Downward API** permite que un contenedor conozca datos de su propio pod (nombre, namespace, IP, nodo, etiquetas…) sin tener que consultar la API. Se pasan como variable de entorno con `valueFrom.fieldRef`.

## Situación
Una app necesita incluir su nombre de pod y el nodo donde corre en sus logs, y esos valores cambian en cada pod, así que no se pueden escribir a mano.

## Qué tienes que conseguir
En `c0306`, un pod `whoami` (`busybox:1.37`, comando `sleep 3600`) con:
- `POD_NAME` = el nombre del pod.
- `NODE_NAME` = el nodo donde corre.
- Ambos obtenidos de la API de Kubernetes (`fieldRef`), no escritos a mano.

## Dónde trabajar
`kubectl -n c0306 …`. Mira `kubectl explain pod.spec.containers.env.valueFrom.fieldRef`.
