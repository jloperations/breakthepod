When endpoints are present but connections are refused, the fault is usually in `targetPort`: the Service forwards to a port where nobody listens.

```bash
$K patch svc web -n c0402 --type=json -p '[{"op":"replace","path":"/spec/ports/0/targetPort","value":80}]'
sleep 3
```
