A tag is just a pointer to a digest; two tags can point to the same content. The full name (`host:port/repo:tag`) decides which registry it is pushed to.

```bash
docker pull -q alpine:3.21 >/dev/null
for t in v1 stable; do docker tag alpine:3.21 localhost:5001/lab/tools:$t; docker push -q localhost:5001/lab/tools:$t >/dev/null; done
```
