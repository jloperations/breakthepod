# 04-08 · A certificate signed by a local CA

## Context
**cert-manager** automates TLS certificates: you declare a `Certificate` resource and it requests it from an issuer (`Issuer` or `ClusterIssuer`), stores the result in a Secret and renews it before it expires. Here the issuer is a local lab CA.

## Situation
Internal services need TLS with certificates that renew themselves. cert-manager and a `ClusterIssuer` named `lab-ca` are already installed.

## What you need to achieve
In `c0408`, a `Certificate` named `web-tls` with:
- DNS name `web.lab.local`.
- Issued by ClusterIssuer `lab-ca`.
- Stored in Secret `web-tls`.
- **24 h validity** and **renewal 8 h before** expiry.
- In `Ready` state.

## Where to work
`kubectl -n c0408 …`. Look at `kubectl explain certificate.spec` (fields `duration` and `renewBefore`).
