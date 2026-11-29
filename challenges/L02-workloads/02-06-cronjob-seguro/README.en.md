# 02-06 · Scheduled task without overlaps

## Context
A **CronJob** launches Jobs on a cron schedule (`* * * * *` = every minute). If a run takes longer than the interval, by default they overlap; `concurrencyPolicy` controls that. Also, each run leaves a Job in the history and you should limit how many are kept.

## Situation
A periodic report must not run twice at the same time or fill the cluster with old Jobs.

## What you need to achieve
In `c0206`, a CronJob named `report` (`busybox:1.37`, command `date`) that:
- Runs **every minute**.
- Does **not start** a new run while the previous one is still going.
- Keeps only **1** successful and **1** failed Job in history.

## Where to work
`kubectl -n c0206 …`. Look at `kubectl explain cronjob.spec`.
