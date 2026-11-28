Los selectores son el pegamento de Kubernetes (Services, Deployments, NetworkPolicies). `-l` te permite operar por conjuntos.

```bash
$K label pods -n c0107 -l app=api env=prod
```
