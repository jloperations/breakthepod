## Pista 1
Las NetworkPolicy son aditivas: una política que selecciona un pod lo aísla salvo lo permitido.
## Pista 2
Una política `podSelector: {}` con `policyTypes: [Ingress]` y sin reglas deniega todo.
## Pista 3
Añade una segunda política sobre `app=web` con `ingress.from.podSelector.matchLabels.role=allowed`, puerto 80.
