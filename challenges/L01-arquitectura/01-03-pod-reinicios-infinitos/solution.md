`restartPolicy: Always` (el valor por defecto) reinicia el contenedor aunque salga con 0. Para tareas
de una sola ejecución usa `Never` u `OnFailure` (o un Job). Como el campo es inmutable, se recrea el pod.
Ver [Restart policy](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy).
