## Pista 1
Un Service envía tráfico a pods por medio de su `selector`. ¿Qué pods selecciona ahora?
## Pista 2
Compara `kubectl get svc api -n lab-0102 -o yaml` con `kubectl get pods -n lab-0102 --show-labels`.
## Pista 3
El selector del Service debe ser `app: api`: `kubectl patch svc api -n lab-0102 -p '{"spec":{"selector":{"app":"api"}}}'`
