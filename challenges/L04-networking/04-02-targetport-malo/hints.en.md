## Hint 1
The endpoints exist: the selector is fine. What about the container port?
## Hint 2
`targetPort` must be the port where the process (nginx) listens.
## Hint 3
`kubectl patch svc web -n c0402 -p '{"spec":{"ports":[{"port":80,"targetPort":80}]}}'`
