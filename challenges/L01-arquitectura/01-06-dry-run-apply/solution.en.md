Generating YAML with `--dry-run=client -o yaml` is the standard shortcut in the CKA/CKAD exam and the source of good versionable manifests.

```bash
$K create deploy web -n c0106 --image=nginx:1.27-alpine --replicas=3 --dry-run=client -o yaml > $WORK/web.yaml
$K apply -f $WORK/web.yaml
```
