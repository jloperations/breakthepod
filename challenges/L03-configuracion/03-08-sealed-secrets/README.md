# 03-08 · Secretos que sí se pueden subir a git

## Contexto
Un Secret solo está codificado en base64: cualquiera que vea el YAML lo lee. **Sealed Secrets** soluciona esto: la herramienta `kubeseal` lo cifra con la clave pública del clúster y genera un `SealedSecret`, que sí es seguro guardar en git. Un controlador dentro del clúster lo descifra y crea el Secret real.

## Situación
El equipo quiere versionar los secretos en git sin exponerlos. El controlador ya está instalado en `kube-system`.

## Qué tienes que conseguir
En `c0308`:
- Un `SealedSecret` llamado `api-key` creado con `kubeseal` a partir de un Secret con `token=abc123`.
- Que el controlador genere por sí mismo el Secret `api-key` con ese valor.
- **No crear el Secret directamente** con `kubectl`.

## Dónde trabajar
Genera el Secret con `kubectl create secret … --dry-run=client -o yaml` y pásalo a `kubeseal` (`--controller-namespace kube-system`).
