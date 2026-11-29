`ErrImagePull`/`ImagePullBackOff` is almost always a mistyped name/tag, an unreachable registry or missing credentials. `describe` and the Events tell you. On a live pod, the image is one of the few things you can change.

```bash
$K set image pod/frontend frontend=nginx:1.27-alpine -n c0108
$K wait pod/frontend -n c0108 --for=condition=Ready --timeout=120s
```
