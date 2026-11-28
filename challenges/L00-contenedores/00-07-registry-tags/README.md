# 00-07 · Publicar en el registry local

## Contexto
Un **registry** es el almacén de imágenes. Una misma imagen puede tener varios tags (`v1`, `stable`…) que son solo nombres distintos para el mismo contenido. Para publicar en otro registry hay que ponerle a la imagen un nombre que lo incluya (`docker tag`) y luego subirla (`docker push`).

## Situación
Quieres publicar Alpine en tu registry local con una versión fija y un alias "estable".

## Qué tienes que conseguir
- Descargar `alpine:3.21`.
- Publicarla en `localhost:5001` como repositorio `lab/tools`.
- Con **dos tags**: `v1` y `stable`.
- Ambos tags deben apuntar exactamente al mismo contenido (mismo digest).

## Dónde trabajar
Tu terminal, con `docker pull`, `docker tag` y `docker push`.
