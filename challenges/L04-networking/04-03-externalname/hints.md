## Pista 1
Existe un tipo de Service que solo devuelve un CNAME.
## Pista 2
`kubectl create service externalname`.
## Pista 3
`kubectl create service externalname legacy -n c0403 --external-name legacy.example.internal`
