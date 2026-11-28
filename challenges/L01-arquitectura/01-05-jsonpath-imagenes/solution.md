`-o jsonpath` evita parsear texto; es la base de scripts fiables con kubectl.

```bash
$K get pods -n c0105 -o jsonpath='{.items[*].spec.containers[*].image}' | tr ' ' '\n' | sort -u > $WORK/images.txt
```
