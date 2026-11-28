# k8slab · edición gratuita

Laboratorio local de Kubernetes con retos que se validan solos: 40 retos, niveles 0–4
(contenedores, arquitectura, workloads, configuración y networking).

## Requisitos
- macOS con Apple Silicon (Intel sin probar)
- 8 GB de RAM como mínimo, 16 GB recomendados
- 20 GB de disco libre y conexión a internet

## Instalación
```bash
./install.sh --check   # diagnostica sin cambiar nada
./install.sh           # instala OrbStack y herramientas, y levanta el clúster
source .venv/bin/activate
```
El clúster (kind, 1+3 nodos, Cilium, MetalLB, registry en localhost:5001) deja tu `kubectl`
en el contexto `kind-k8slab`. OrbStack tiene sus propias condiciones de licencia para uso comercial.

## Uso
```bash
k8slab list
k8slab start 00-01
k8slab check
k8slab hint            # cada pista resta XP
k8slab ui              # panel web en http://localhost:9095
make down              # borra el clúster; el progreso queda en ~/.k8slab
```
