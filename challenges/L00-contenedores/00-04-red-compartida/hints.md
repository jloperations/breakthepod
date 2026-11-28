## Pista 1
Docker permite unirse a la red de otro contenedor.
## Pista 2
`--network container:<nombre>`.
## Pista 3
`docker run -d --name lab00-probe --network container:lab00-web busybox:1.37 sleep 3600`
