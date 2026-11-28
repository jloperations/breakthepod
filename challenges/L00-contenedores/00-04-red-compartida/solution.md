Los *network namespaces* se pueden compartir. Los contenedores de un Pod comparten el netns (por eso hablan por `localhost`) gracias al contenedor `pause`.

```bash
docker run -d --name lab00-probe --network container:lab00-web busybox:1.37 sleep 3600
```
