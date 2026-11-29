## Hint 1
`kubectl describe pod` → look at the Events section.
## Hint 2
The event says which image cannot be pulled. Is it correct?
## Hint 3
`kubectl set image pod/frontend frontend=nginx:1.27-alpine -n c0108`
