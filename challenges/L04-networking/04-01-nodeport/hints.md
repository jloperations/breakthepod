## Pista 1
`kubectl expose` crea Services.
## Pista 2
`--type=NodePort`; para fijar el puerto edita el Service o genera YAML.
## Pista 3
`kubectl expose deploy web -n c0401 --port=80 --type=NodePort` + `kubectl patch` del nodePort.
