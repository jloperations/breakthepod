# 01-07 · Label only what you should

## Context
**Selectors** (`-l key=value`) let a command act on every resource matching a label instead of one by one. And `kubectl label` adds or changes labels.

## Situation
Pods from different apps live together in `c0107`. Only those of app `api` must be marked as production.

## What you need to achieve
- **All** pods with `app=api` must also carry `env=prod`.
- The other pods must **not** carry `env`.
- All 4 pods must still exist (do not delete anything).

## Where to work
`kubectl -n c0107 label …`. First list with `get pods --show-labels` or `-l app=api` to check what you are about to touch.
