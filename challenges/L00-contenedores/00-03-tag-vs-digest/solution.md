El tag es un puntero mutable; el digest es el hash del contenido. Para producción (y para Kyverno/cosign después) se fija por digest.

```bash
$K run pinned -n c0003 --image=localhost:5001/lab/app@$(cat $WORK/digest) -- sleep 3600
$K wait pod/pinned -n c0003 --for=condition=Ready --timeout=90s
```
