## Hint 1
A Service sends traffic to pods through its `selector`. Which pods does it select right now?
## Hint 2
Compare `kubectl get svc api -n lab-0102 -o yaml` with `kubectl get pods -n lab-0102 --show-labels`.
## Hint 3
The Service selector must be `app: api`: `kubectl patch svc api -n lab-0102 -p '{"spec":{"selector":{"app":"api"}}}'`
