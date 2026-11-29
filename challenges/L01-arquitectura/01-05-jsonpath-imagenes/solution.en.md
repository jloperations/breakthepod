`-o jsonpath` avoids parsing text; it is the basis of reliable kubectl scripts.

```bash
$K get pods -n c0105 -o jsonpath='{.items[*].spec.containers[*].image}' | tr ' ' '\n' | sort -u > $WORK/images.txt
```
