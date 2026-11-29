## Hint 1
NetworkPolicies are additive: a policy that selects a pod isolates it except for what is allowed.
## Hint 2
A policy `podSelector: {}` with `policyTypes: [Ingress]` and no rules denies everything.
## Hint 3
Add a second policy on `app=web` with `ingress.from.podSelector.matchLabels.role=allowed`, port 80.
