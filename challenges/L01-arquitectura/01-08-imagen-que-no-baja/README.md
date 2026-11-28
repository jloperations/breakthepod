# 01-08 · Pod atascado al arrancar

## Contexto
Un pod puede estar creado y aun así no arrancar. En `kubectl describe pod`, la sección *Events* explica qué está intentando Kubernetes y qué le falla. Es el primer sitio al que mirar cuando un pod no llega a `Running`.

## Situación
**08:15** — Tras un despliegue, el pod `frontend` de `c0108` lleva minutos sin arrancar y `kubectl get pods` no lo muestra como `Running`.

## Qué tienes que conseguir
- Que el pod `frontend` quede en `Running`.
- Usando la imagen `nginx:1.27-alpine`.

## Dónde trabajar
`kubectl -n c0108 get pods`, `describe pod` y `get events`. Si necesitas cambiar la imagen, `kubectl set image` o recrear el pod.
