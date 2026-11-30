## Hint 1
`docker exec btp-worker ...` gives you a shell on the node.
## Hint 2
`crictl --help`: find the subcommand that pulls images.
## Hint 3
`docker exec btp-worker crictl pull localhost:5001/lab/crictl-demo:1`
