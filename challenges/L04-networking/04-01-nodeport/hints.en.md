## Hint 1
`kubectl expose` creates Services.
## Hint 2
`--type=NodePort`; to pin the port edit the Service or generate YAML.
## Hint 3
`kubectl expose deploy web -n c0401 --port=80 --type=NodePort` + `kubectl patch` the nodePort.
