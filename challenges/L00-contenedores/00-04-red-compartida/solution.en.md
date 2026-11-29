*Network namespaces* can be shared. The containers in a Pod share the netns (that is why they talk over `localhost`) thanks to the `pause` container.

```bash
docker run -d --name lab00-probe --network container:lab00-web busybox:1.37 sleep 3600
```
