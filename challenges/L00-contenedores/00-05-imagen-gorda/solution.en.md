Each `COPY` creates a layer with everything copied. `.dockerignore` shrinks the context and the layers; it also speeds up the build and the cache.

```bash
echo big.bin > $WORK/.dockerignore
docker build -q -t localhost:5001/lab/bloated:1 $WORK >/dev/null
```
