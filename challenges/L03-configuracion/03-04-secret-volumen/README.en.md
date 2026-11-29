# 03-04 · Read-only private key

## Context
Secrets can also be mounted as **files** inside the container (one file per key). That is the usual way for keys and certificates. File permissions are controlled with `defaultMode`, written in octal (`0400` = only the owner can read).

## Situation
A private key should not be readable by other processes in the container.

## What you need to achieve
In `c0304`:
- A Secret `tls-key` with key `key.pem` (any content).
- A pod `signer` (`busybox:1.37`, command `sleep 3600`) that mounts it at **`/etc/keys`**.
- With **0400** permissions on the mounted files.

## Where to work
`kubectl -n c0304 …`. Check with `kubectl -n c0304 exec signer -- ls -l /etc/keys`. Note: in YAML octal `0400` is written `0400` but in JSON it is `256`.
