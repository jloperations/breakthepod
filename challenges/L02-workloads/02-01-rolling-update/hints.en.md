## Hint 1
The strategy lives in `spec.strategy`.
## Hint 2
`rollingUpdate.maxSurge` and `maxUnavailable`.
## Hint 3
`kubectl patch deploy web -n c0201 -p '{"spec":{"strategy":{"rollingUpdate":{"maxSurge":1,"maxUnavailable":0}}}}'` and then `kubectl set image`.
