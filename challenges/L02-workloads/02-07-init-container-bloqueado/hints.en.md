## Hint 1
`kubectl logs app -c wait-cache -n c0207`.
## Hint 2
It is waiting to resolve the DNS name `cache`. Which object creates DNS names?
## Hint 3
`kubectl expose pod cache -n c0207 --port=80 --name=cache`
