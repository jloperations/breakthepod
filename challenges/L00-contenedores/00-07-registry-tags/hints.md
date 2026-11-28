## Pista 1
Un tag nuevo se crea con `docker tag`.
## Pista 2
Primero `docker pull alpine:3.21`, luego etiqueta con el nombre completo del registry.
## Pista 3
`docker tag alpine:3.21 localhost:5001/lab/tools:v1` (y `:stable`), después `docker push` de cada uno.
