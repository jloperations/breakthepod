# 04-05 · Solo entran los autorizados

## Contexto
Por defecto, en Kubernetes **cualquier pod puede hablar con cualquier otro**. Una **NetworkPolicy** lo restringe: en cuanto un pod queda seleccionado por una política, solo se permite el tráfico que esa política enumera. Una política con selector vacío (`podSelector: {}`) y sin reglas "deniega todo por defecto".

## Situación
En `c0405` el servicio `web` acepta tráfico de cualquiera. Seguridad quiere cerrarlo.

## Qué tienes que conseguir
- **Denegar por defecto** todo el tráfico de entrada del namespace.
- Permitir tráfico hacia `web` por el **puerto 80** **solo desde pods con la etiqueta `role=allowed`**.
- Comprobación: `client-ok` (con `role=allowed`) llega a `web` y `client-bad` queda bloqueado.

## Dónde trabajar
`kubectl -n c0405 …`. Prueba con `kubectl exec client-ok -n c0405 -- wget -qO- -T3 http://web` y lo mismo con `client-bad`.
