## Pista 1
`kubectl logs app -c wait-cache -n c0207`.
## Pista 2
Espera resolver el nombre DNS `cache`. ¿Qué objeto crea nombres DNS?
## Pista 3
`kubectl expose pod cache -n c0207 --port=80 --name=cache`
