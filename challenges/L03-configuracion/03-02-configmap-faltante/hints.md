## Pista 1
`kubectl describe pod web -n c0302` → Events.
## Pista 2
El evento nombra el ConfigMap y la clave que faltan.
## Pista 3
`kubectl create cm settings -n c0302 --from-literal=mode=fast`
