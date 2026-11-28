# 01-07 · Etiquetar solo lo que toca

## Contexto
Los **selectores** (`-l clave=valor`) permiten que un comando actúe sobre todos los recursos que cumplan una etiqueta, en vez de ir uno a uno. Y `kubectl label` añade o cambia etiquetas.

## Situación
En `c0107` conviven pods de distintas apps. Hay que marcar como producción solo los de la app `api`.

## Qué tienes que conseguir
- Que **todos** los pods con `app=api` lleven además `env=prod`.
- Que el resto de pods **no** lleven `env`.
- Que sigan existiendo los 4 pods (no borres nada).

## Dónde trabajar
`kubectl -n c0107 label …`. Primero lista con `get pods --show-labels` o `-l app=api` para comprobar qué vas a tocar.
