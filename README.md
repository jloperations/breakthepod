# k8slab · edición gratuita

Laboratorio de Kubernetes que corre en tu Mac. Cada reto prepara (o rompe) algo en un clúster
de verdad, tú lo resuelves con tus herramientas y `k8slab check` comprueba el resultado.

> **Estado:** proyecto recién publicado. La instalación en un Mac completamente limpio
> todavía no está probada. Si falla, abre un issue.

## Qué hace

- **40 retos** en 5 niveles; 11 de ellos son de diagnóstico: algo está roto y hay que averiguar por qué.
- **Corrección automática** contra el estado real del clúster o de Docker.
- **3 pistas por reto** y solución explicada.
- **XP, niveles e insignias.** Un nivel se desbloquea al superar al menos el 70 % del anterior (6 de 8).
- **Panel web local** y CLI.
- **Tutor de preguntas** (`hint-ai`) y **revisor de manifiestos** (`review`), basados en reglas:
  no usan ningún modelo de IA ni envían tus datos fuera.

## Qué no hace

- **No es un curso.** No hay vídeos ni temario guiado: se aprende resolviendo.
- **No es un simulador de examen** ni material oficial de CKA, CKAD o CKS. Sirve para practicar
  parte de esos temarios, no para cubrirlos enteros.
- **No incluye** almacenamiento, scheduling, salud, escalado, seguridad avanzada, empaquetado,
  observabilidad, operación del clúster ni GitOps.
- **No funciona en Windows ni Linux.** En Mac Intel no está probado.
- **No sirve para producción.** Usa configuraciones pensadas solo para un laboratorio local.
- **No usa la nube.** No necesitas cuenta de AWS, GCP o Azure.

## Retos

| Nivel | Tema | Practicas |
|---|---|---|
| 0 | Contenedores | límites de recursos, usuario no root, tags y digests, redes, multi-stage, registry, `crictl` |
| 1 | Arquitectura | pods, labels, services, contextos, `jsonpath`, dry-run, errores de arranque |
| 2 | Workloads | rolling update, rollback, StatefulSet, DaemonSet, Job, CronJob, init containers |
| 3 | Configuración | ConfigMap, Secret, Downward API, volúmenes proyectados, Sealed Secrets |
| 4 | Networking | NodePort, DNS, NetworkPolicy, Gateway API, certificados con cert-manager |

## Requisitos

- macOS con Apple Silicon
- 8 GB de RAM como mínimo, 16 GB recomendados
- 20 GB de disco libre
- Conexión a internet (descarga imágenes y componentes)
- Saber moverte por la terminal. Ayuda conocer lo básico de Docker.

## Instalación

```bash
git clone https://github.com/jloperations/k8slab-free.git
cd k8slab-free
./install.sh --check   # solo diagnostica, no cambia nada
./install.sh           # instala lo que falte y levanta el clúster
source .venv/bin/activate
```

`./install.sh --no-cluster` instala las herramientas sin crear el clúster (después: `make up`).

### Qué cambia en tu equipo

Léelo antes de ejecutarlo:

- Instala con Homebrew: OrbStack, `kind`, `kubectl`, `helm`, `cilium-cli`, `kubeseal` y Python.
  Si no tienes Homebrew, pregunta antes de instalarlo.
- Crea un clúster `kind` llamado `k8slab` (1 control-plane y 3 workers) con Cilium, MetalLB y
  metrics-server, y un registry en `localhost:5001`.
- **Cambia tu contexto activo de `kubectl` a `kind-k8slab`.** La solución del reto 01-04 crea
  además un contexto `lab-dev`.
- Crea `.venv/` en la carpeta del proyecto y guarda tu progreso en `~/.k8slab/`.
- Algunos retos descargan componentes (Sealed Secrets, cert-manager) y crean contenedores Docker.

OrbStack tiene su propia licencia; revísala, sobre todo si es un equipo de trabajo.

## Uso

```bash
k8slab list                 # retos y estado
k8slab start 00-01          # prepara el reto y muestra el enunciado
k8slab check                # corrige el reto activo
```

| Comando | Para qué |
|---|---|
| `k8slab show` | releer el enunciado sin tocar nada |
| `k8slab hint` | siguiente pista (−5 XP) |
| `k8slab hint-ai` | preguntas guía según el estado del clúster (no resta XP) |
| `k8slab solution` | solución, tras las 3 pistas o con `--force` |
| `k8slab restart` | rehacer el reto desde cero (**borra tu trabajo en él**) |
| `k8slab reset` | limpiar los recursos del reto |
| `k8slab status` / `k8slab badges` | progreso e insignias |
| `k8slab pause` / `k8slab resume` | parar el clúster y retomarlo |
| `k8slab review <ruta>` | revisar tus manifiestos |
| `k8slab ui` / `k8slab ui --stop` | panel en http://localhost:9095 |

Se puede filtrar con `k8slab list --level 2` o `--cert CKAD`.

## Problemas frecuentes

**El check dice que algo no existe, pero yo lo veo.**
Casi siempre lo has creado en otro clúster.

```bash
kubectl config current-context           # debe ser kind-k8slab
kubectl config use-context kind-k8slab
```

**`command not found: k8slab`.** Activa el entorno en cada terminal nueva: `source .venv/bin/activate`.

**Docker no responde.** Abre OrbStack y espera a que arranque.

**El puerto 5001 está ocupado.** `lsof -nP -iTCP:5001 -sTCP:LISTEN` muestra quién lo usa.

**El clúster va lento o los pods quedan en `Pending` sin que el reto lo explique.** Cierra
aplicaciones pesadas, sube la memoria en los ajustes de OrbStack y limpia retos antiguos con
`k8slab reset <id>`.

**Quiero un clúster nuevo.** `make down` y después `make up`. El progreso se conserva.

## Desinstalar

```bash
k8slab reset --all     # limpia los recursos de los retos
make down              # borra el clúster y el registry
rm -rf ~/.k8slab       # borra tu progreso (opcional)
```

Después puedes borrar la carpeta del proyecto. Las herramientas instaladas con Homebrew se
quedan; desinstálalas con `brew uninstall` si no las usas para otra cosa.

## Desarrollo

```bash
make test-units         # panel e insignias, sin clúster
make test-challenges    # prueba todos los retos (reinicia sus entornos)
```

## Feedback

Abre un issue indicando el reto, el comando, la salida completa, tu modelo de Mac y la RAM.
Revisa antes que la salida no incluya datos privados.

## Licencia

Gratis **solo para aprendizaje personal**. No es código abierto: no se permite redistribuirlo,
venderlo ni usarlo en formación o en empresas sin permiso escrito. Ver [LICENSE](LICENSE).

Proyecto independiente, sin afiliación con la CNCF, la Linux Foundation ni los proyectos citados.
Se ofrece sin garantías.
