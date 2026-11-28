ExternalName crea un registro CNAME en CoreDNS: sin IP virtual ni balanceo. Útil para migrar un sistema externo al clúster sin cambiar el código.

```bash
$K create service externalname legacy -n c0403 --external-name legacy.example.internal
```
