# 02-08 · El contenedor al que matan

## Contexto
`kubectl describe pod` muestra el último estado de cada contenedor: por qué terminó y con qué código. Un contenedor que se reinicia sin parar acaba en `CrashLoopBackOff`; la razón concreta de cada caída hay que buscarla ahí, no en el nombre del estado.

## Situación
**04:47** — El deployment `hungry` de `c0208` está en `CrashLoopBackOff` y el último estado de su contenedor aparece como terminado por el sistema, no por la aplicación.

## Qué tienes que conseguir
- Que el deployment `hungry` quede **estable, con 1 réplica disponible**.
- **Sin modificar el comando** del contenedor: el código de la app es correcto.

## Dónde trabajar
`kubectl -n c0208 describe pod` (mira *Last State* y *Reason*) y `kubectl -n c0208 get deploy hungry -o yaml`.
