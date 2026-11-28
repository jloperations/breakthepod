## Pista 1
¿Necesita el binario final el compilador?
## Pista 2
Dos `FROM`: compila en el primero, copia con `COPY --from=` a una base mínima (`scratch`/distroless).
## Pista 3
Compila con `CGO_ENABLED=0` para un binario estático y úsalo en `FROM scratch`.
