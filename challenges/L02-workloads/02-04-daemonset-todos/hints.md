## Pista 1
¿Por qué un DaemonSet normal no llega al control-plane?
## Pista 2
El nodo control-plane tiene un *taint*.
## Pista 3
Añade una toleration `operator: Exists` con `effect: NoSchedule` a la plantilla del pod.
