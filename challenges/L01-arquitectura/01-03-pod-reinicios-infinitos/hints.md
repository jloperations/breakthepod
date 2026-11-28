## Pista 1
Con restartPolicy `Always` el kubelet reinicia el contenedor aunque termine con éxito.
## Pista 2
`restartPolicy` es inmutable en un pod: hay que recrearlo. Otras opciones: `OnFailure` y `Never`.
## Pista 3
`kubectl delete pod migrate -n lab-0103` y `kubectl run migrate -n lab-0103 --image=busybox:1.37 --restart=Never -- sh -c 'echo migrated; exit 0'`
