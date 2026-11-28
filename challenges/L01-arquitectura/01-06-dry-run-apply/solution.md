Generar YAML con `--dry-run=client -o yaml` es el atajo estándar en el examen CKA/CKAD y el origen de buenos manifiestos versionables.

```bash
$K create deploy web -n c0106 --image=nginx:1.27-alpine --replicas=3 --dry-run=client -o yaml > $WORK/web.yaml
$K apply -f $WORK/web.yaml
```
