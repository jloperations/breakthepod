## Hint 1
Which Dockerfile instruction sets the process user?
## Hint 2
`USER` before `CMD`; a numeric UID (e.g. 10001) works.
## Hint 3
Add `USER 10001`, then `docker build -t localhost:5001/lab/hello:1 ~/.k8slab/work/00-02 && docker push localhost:5001/lab/hello:1`.
