## Hint 1
A digest looks like `sha256:...`. Where can you see it?
## Hint 2
`docker images --digests` or the registry API (`curl -sI -H 'Accept: application/vnd.oci.image.index.v1+json' ...`).
## Hint 3
`kubectl run pinned -n c0003 --image=localhost:5001/lab/app@sha256:<digest>`
