# 01-06 · Del dry-run al apply

## Contexto
Escribir YAML a mano es lento. `kubectl create … --dry-run=client -o yaml` **genera** el manifiesto sin crear nada, y `kubectl apply -f` lo aplica de forma declarativa (queda registrado lo que aplicaste). Es el flujo base para versionar manifiestos.

## Situación
Quieres un Deployment guardado en un fichero, revisable, antes de tocar el clúster.

## Qué tienes que conseguir
- Un fichero `~/.k8slab/work/01-06/web.yaml` con un Deployment `web`: imagen `nginx:1.27-alpine`, **3 réplicas**, namespace `c0106`.
- El fichero generado con `--dry-run`, no escrito a mano desde cero.
- El deployment creado en el clúster con `kubectl apply -f`.

## Dónde trabajar
`kubectl -n c0106 …` y redirección de salida (`> fichero`).
