`ErrImagePull`/`ImagePullBackOff` casi siempre es un nombre/tag mal escrito, un registry inaccesible o falta de credenciales. `describe` y los Events lo dicen. De un pod solo se puede cambiar la imagen en caliente.

```bash
$K set image pod/frontend frontend=nginx:1.27-alpine -n c0108
$K wait pod/frontend -n c0108 --for=condition=Ready --timeout=120s
```
