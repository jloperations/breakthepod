# 04-08 · Certificado firmado por una CA local

## Contexto
**cert-manager** automatiza los certificados TLS: tú declaras un recurso `Certificate` y él lo pide a un emisor (`Issuer` o `ClusterIssuer`), guarda el resultado en un Secret y lo renueva antes de que caduque. Aquí el emisor es una CA local de laboratorio.

## Situación
Los servicios internos necesitan TLS con certificados que se renueven solos. cert-manager y un `ClusterIssuer` llamado `lab-ca` ya están instalados.

## Qué tienes que conseguir
En `c0408`, un `Certificate` llamado `web-tls` con:
- Nombre DNS `web.lab.local`.
- Emitido por el ClusterIssuer `lab-ca`.
- Guardado en el Secret `web-tls`.
- **Vigencia de 24 h** y **renovación 8 h antes** de caducar.
- En estado `Ready`.

## Dónde trabajar
`kubectl -n c0408 …`. Mira `kubectl explain certificate.spec` (campos `duration` y `renewBefore`).
