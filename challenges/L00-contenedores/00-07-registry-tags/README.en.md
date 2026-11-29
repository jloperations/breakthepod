# 00-07 · Publishing to the local registry

## Context
A **registry** is the image warehouse. One image can have several tags (`v1`, `stable`…) that are just different names for the same content. To publish to another registry you give the image a name that includes it (`docker tag`) and then push it (`docker push`).

## Situation
You want to publish Alpine in your local registry with a fixed version and a "stable" alias.

## What you need to achieve
- Pull `alpine:3.21`.
- Publish it in `localhost:5001` as repository `lab/tools`.
- With **two tags**: `v1` and `stable`.
- Both tags must point to exactly the same content (same digest).

## Where to work
Your terminal, with `docker pull`, `docker tag` and `docker push`.
