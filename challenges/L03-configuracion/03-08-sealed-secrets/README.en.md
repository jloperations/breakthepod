# 03-08 · Secrets you can actually push to git

## Context
A Secret is only base64-encoded: anyone who sees the YAML can read it. **Sealed Secrets** solves this: the `kubeseal` tool encrypts it with the cluster's public key and produces a `SealedSecret`, which is safe to keep in git. A controller inside the cluster decrypts it and creates the real Secret.

## Situation
The team wants to version secrets in git without exposing them. The controller is already installed in `kube-system`.

## What you need to achieve
In `c0308`:
- A `SealedSecret` named `api-key` created with `kubeseal` from a Secret with `token=abc123`.
- The controller must generate Secret `api-key` with that value by itself.
- **Do not create the Secret directly** with `kubectl`.

## Where to work
Generate the Secret with `kubectl create secret … --dry-run=client -o yaml` and pipe it to `kubeseal` (`--controller-namespace kube-system`).
