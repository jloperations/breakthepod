Cada `COPY` crea una capa con todo lo copiado. `.dockerignore` reduce el contexto y las capas; además acelera el build y la caché.

```bash
echo big.bin > $WORK/.dockerignore
docker build -q -t localhost:5001/lab/bloated:1 $WORK >/dev/null
```
