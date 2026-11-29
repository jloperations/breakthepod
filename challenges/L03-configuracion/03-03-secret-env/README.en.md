# 03-03 · Credentials in a Secret

## Context
A **Secret** is like a ConfigMap but meant for sensitive data (passwords, tokens). A pod can take one value from the Secret as an environment variable with `secretKeyRef`, so the value **is never written in the pod manifest**.

## Situation
A client app needs a database user and password, and we do not want them in plain text in the pod YAML.

## What you need to achieve
In `c0303`:
- A Secret `db-cred` with `user=admin` and `password=Sup3rS3cret`.
- A pod `client` (`busybox:1.37`, command `sleep 3600`) with variables `DB_USER` and `DB_PASSWORD` **taken from the Secret** with `secretKeyRef`.
- Inside the container, `DB_PASSWORD` must be `Sup3rS3cret`.

## Where to work
`kubectl -n c0303 create secret generic …` and a YAML for the pod.
