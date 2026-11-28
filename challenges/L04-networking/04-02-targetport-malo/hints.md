## Pista 1
Los endpoints existen: el selector está bien. ¿Y el puerto del contenedor?
## Pista 2
`targetPort` debe ser el puerto donde escucha el proceso (nginx).
## Pista 3
`kubectl patch svc web -n c0402 -p '{"spec":{"ports":[{"port":80,"targetPort":80}]}}'`
