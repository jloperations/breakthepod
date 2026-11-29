## Hint 1
`kubectl describe pod web -n c0302` → Events.
## Hint 2
The event names the missing ConfigMap and key.
## Hint 3
`kubectl create cm settings -n c0302 --from-literal=mode=fast`
