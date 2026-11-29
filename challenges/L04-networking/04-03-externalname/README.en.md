# 04-03 · Alias to an external service

## Context
An **ExternalName** Service balances nothing and has no endpoints: it just returns a DNS record (CNAME) to another name. It lets the app code use a stable internal name even if the real system lives outside the cluster.

## Situation
The app calls `legacy` inside the cluster, but that system lives outside, at `legacy.example.internal`.

## What you need to achieve
In `c0403`, a Service named `legacy` of type **ExternalName** pointing to `legacy.example.internal`.

## Where to work
`kubectl -n c0403 create service externalname --help`.
