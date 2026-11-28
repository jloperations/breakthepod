## Pista 1
Los límites se pasan a `docker run`.
## Pista 2
Mira `--memory` y `--cpus` en `docker run --help`.
## Pista 3
`docker run -d --name lab00-limits --memory=64m --cpus=0.5 busybox:1.37 sleep 3600`
