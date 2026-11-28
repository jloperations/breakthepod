## Pista 1
La estrategia vive en `spec.strategy`.
## Pista 2
`rollingUpdate.maxSurge` y `maxUnavailable`.
## Pista 3
`kubectl patch deploy web -n c0201 -p '{"spec":{"strategy":{"rollingUpdate":{"maxSurge":1,"maxUnavailable":0}}}}'` y después `kubectl set image`.
