# 00-03 · Tags mutables, digests inmutables

## Contexto
Un **tag** (`app:1`) es una etiqueta que se puede mover: mañana puede apuntar a otra imagen distinta. Un **digest** (`app@sha256:…`) identifica un contenido concreto y nunca cambia. Para despliegues reproducibles se usa el digest.

## Situación
El equipo de release quiere garantizar que el pod ejecute siempre exactamente la misma imagen, aunque alguien vuelva a publicar `lab/app:1`.

## Qué tienes que conseguir
- En el namespace `c0003`, un pod llamado `pinned`.
- Que use la imagen `localhost:5001/lab/app` **referenciada por su digest**, no por tag.
- Que el digest sea el de la imagen publicada en el registry.
- Que el pod quede en estado `Running`.

> Ojo: la imagen es un `busybox` sin proceso propio; si no le das un comando, arranca y termina al instante. Pásale `sleep 3600` para que siga vivo.

## Dónde trabajar
Con `kubectl -n c0003 …`. El digest está guardado en `~/.k8slab/work/00-03/digest`; también lo da `crane digest localhost:5001/lab/app:1`. Recuerda: la imagen por digest se escribe `repositorio@sha256:…`, y debe ser un **Pod**, no un Deployment.
