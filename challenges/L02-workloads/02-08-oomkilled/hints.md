## Pista 1
`kubectl describe pod`: mira `Last State` y `Reason`.
## Pista 2
`OOMKilled` (137): el contenedor superó su límite de memoria.
## Pista 3
`kubectl set resources deploy hungry -n c0208 --limits=memory=256Mi`
