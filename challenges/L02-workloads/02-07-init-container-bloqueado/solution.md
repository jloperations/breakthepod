Los init containers se ejecutan en orden y bloquean el pod hasta terminar con éxito. Aquí esperaba un nombre DNS que solo existe si hay un Service `cache`.

```bash
$K expose pod cache -n c0207 --port=80 --name=cache
$K wait pod/app -n c0207 --for=condition=Ready --timeout=120s
```
