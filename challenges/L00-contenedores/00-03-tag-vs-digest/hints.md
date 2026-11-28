## Pista 1
Un digest se ve como `sha256:...`. ¿Dónde lo ves?
## Pista 2
`docker images --digests` o la API del registry (`curl -sI -H 'Accept: application/vnd.oci.image.index.v1+json' ...`).
## Pista 3
`kubectl run pinned -n c0003 --image=localhost:5001/lab/app@sha256:<digest>`
