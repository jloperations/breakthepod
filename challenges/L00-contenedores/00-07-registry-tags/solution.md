Un tag es solo un puntero a un digest; dos tags pueden apuntar al mismo contenido. El nombre completo (`host:puerto/repo:tag`) decide a qué registry se sube.

```bash
docker pull -q alpine:3.21 >/dev/null
for t in v1 stable; do docker tag alpine:3.21 localhost:5001/lab/tools:$t; docker push -q localhost:5001/lab/tools:$t >/dev/null; done
```
