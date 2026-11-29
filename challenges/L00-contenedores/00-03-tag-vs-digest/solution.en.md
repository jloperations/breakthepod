A tag is a mutable pointer; a digest is the hash of the content. In production (and later for Kyverno/cosign) you pin by digest.

```bash
$K run pinned -n c0003 --image=localhost:5001/lab/app@$(cat $WORK/digest) -- sleep 3600
$K wait pod/pinned -n c0003 --for=condition=Ready --timeout=90s
```
