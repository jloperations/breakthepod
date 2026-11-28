## Pista 1
¿Qué instrucción del Dockerfile fija el usuario del proceso?
## Pista 2
`USER` antes de `CMD`; un UID numérico (p. ej. 10001) vale.
## Pista 3
Añade `USER 10001`, luego `docker build -t localhost:5001/lab/hello:1 ~/.k8slab/work/00-02 && docker push localhost:5001/lab/hello:1`.
