## Hint 1
Docker lets you join another container's network.
## Hint 2
`--network container:<name>`.
## Hint 3
`docker run -d --name lab00-probe --network container:lab00-web busybox:1.37 sleep 3600`
