Con endpoints presentes pero conexiones rechazadas, el fallo suele estar en `targetPort`: el Service reenvía a un puerto donde nadie escucha.

```bash
$K patch svc web -n c0402 --type=json -p '[{"op":"replace","path":"/spec/ports/0/targetPort","value":80}]'
sleep 3
```
