## Pista 1
`kubectl describe pod` → mira la sección Events.
## Pista 2
El evento dice qué imagen no puede bajar. ¿Es correcta?
## Pista 3
`kubectl set image pod/frontend frontend=nginx:1.27-alpine -n c0108`
