Init containers run in order and block the pod until they succeed. Here it was waiting for a DNS name that only exists if there is a `cache` Service.

```bash
$K expose pod cache -n c0207 --port=80 --name=cache
$K wait pod/app -n c0207 --for=condition=Ready --timeout=120s
```
