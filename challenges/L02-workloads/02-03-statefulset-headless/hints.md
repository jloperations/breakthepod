## Pista 1
Un StatefulSet necesita un Service que le dé DNS por pod.
## Pista 2
Headless = `clusterIP: None`; `serviceName` apunta a él.
## Pista 3
Aplica un Service `clusterIP: None` con selector `app: db` y un StatefulSet con `serviceName: db`, `replicas: 3`.
