# 00-05 · La imagen que pesa demasiado

## Contexto
Cada instrucción del Dockerfile añade una capa a la imagen, y las capas pesan aunque luego borres los ficheros. Una imagen grande tarda más en subir, en bajar y en arrancar en cada nodo. Elegir una base pequeña y no arrastrar cosas innecesarias lo arregla.

## Situación
La imagen `lab/bloated:1` solo contiene un `app.txt` de pocos bytes, pero ocupa muchísimo y se hace pesada de subir al registry.

## Qué tienes que conseguir
- Reconstruir `localhost:5001/lab/bloated:1` para que pese **menos de 15 MB**.
- Que el contenedor siga imprimiendo `hola`.

## Dónde trabajar
El Dockerfile está en `~/.k8slab/work/00-05`. Puedes ver tamaños con `docker images` y capas con `docker history`.
