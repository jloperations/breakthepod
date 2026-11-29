ExternalName creates a CNAME record in CoreDNS: no virtual IP, no load balancing. Useful to migrate an external system into the cluster without changing code.

```bash
$K create service externalname legacy -n c0403 --external-name legacy.example.internal
```
