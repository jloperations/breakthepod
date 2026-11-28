# 00-02 · Imagen que corre como root

## Contexto
Si el proceso de un contenedor corre como **root** y alguien lo explota, tiene más margen para hacer daño. Una buena práctica es que la imagen declare un usuario normal con la instrucción `USER` del Dockerfile.

## Situación
Seguridad ha revisado el Dockerfile de este reto y no lo aprueba: el contenedor arranca como root.

## Qué tienes que conseguir
- Modificar el Dockerfile para que el proceso corra con un usuario **no-root**.
- Construir la imagen `localhost:5001/lab/hello:1` con él.
- Subirla al registry local (`localhost:5001`).

## Dónde trabajar
El Dockerfile está en `~/.k8slab/work/00-02`. Usa `docker build` y `docker push`.
