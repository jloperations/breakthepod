## Hint 1
`kubectl create job` does not have flags for everything. Generate YAML and edit it.
## Hint 2
Fields: `completions`, `parallelism`, `backoffLimit`.
## Hint 3
Apply a Job with `completions: 6`, `parallelism: 2`, `backoffLimit: 1`.
