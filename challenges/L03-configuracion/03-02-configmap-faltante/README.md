# 03-02 · Error de configuración al crear el contenedor

## Contexto
Antes de arrancar un contenedor, Kubernetes tiene que preparar todo lo que el pod declara que necesita. Si algo de eso no está listo, el pod se queda parado en un estado de error que aparece en `kubectl get pods` y se explica en `kubectl describe pod`.

## Situación
**10:05** — El pod `web` de `c0302` no arranca: `kubectl get pods` muestra un error de configuración. La definición del pod es correcta.

## Qué tienes que conseguir
- Que `web` quede en `Running`.
- **Sin modificar la definición del pod.**

## Dónde trabajar
`kubectl -n c0302 get pods`, `describe pod web` y `get events`.
