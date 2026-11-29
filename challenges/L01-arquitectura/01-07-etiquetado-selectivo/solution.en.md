Selectors are the glue of Kubernetes (Services, Deployments, NetworkPolicies). `-l` lets you operate on sets.

```bash
$K label pods -n c0107 -l app=api env=prod
```
