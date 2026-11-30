# BreakThePod

[English](README.en.md)

Retos de Kubernetes para hacer en tu Mac o en Windows. `btp start` te deja un problema montado en un
clúster local, lo resuelves con `kubectl` o `docker` y `btp check` te dice si está bien.

Son 40 retos: contenedores, arquitectura, workloads, configuración y red. En 11 hay algo roto
y te toca averiguar qué.

Ojo: todavía no he probado la instalación en un Mac limpio. Si te falla, abre un issue.

## Si venías de k8slab

Es el mismo proyecto con otro nombre; el comando ahora es `btp`. Tu progreso se copia solo la primera
vez. Antes de instalar, borra el clúster antiguo, que usa el mismo puerto:

```bash
kind delete cluster --name k8slab; docker rm -f k8slab-registry
```

## Instalación en Mac

Necesitas un Mac con Apple Silicon, 8 GB de RAM (mejor 16) y unos 20 GB libres.

```bash
git clone https://github.com/jloperations/breakthepod-free.git
cd breakthepod-free
./install.sh --check   # mira qué te falta, sin tocar nada
./install.sh
source .venv/bin/activate
```

Antes de lanzarlo, que sepas lo que hace: instala con Homebrew lo que falte (OrbStack, kind,
kubectl, helm, cilium-cli, kubeseal y Python), crea un clúster `btp` de 4 nodos y un registry
en `localhost:5001`, y deja tu `kubectl` apuntando a `kind-btp`. El progreso se guarda en
`~/.btp`. OrbStack tiene su propia licencia, mírala si es el equipo del trabajo.

## Instalación en Windows

Funciona sobre WSL2 (Linux dentro de Windows). Está probado de forma automática en Windows Server 2025
con WSL2, **no en un PC con Windows 10 u 11**: si te falla, abre un issue.

Necesitas Windows 10 2004 o posterior (o Windows 11), la virtualización activada en la BIOS, 16 GB
de RAM recomendados y unos 20 GB libres. En PowerShell, como administrador la primera vez:

```powershell
iwr https://raw.githubusercontent.com/jloperations/breakthepod-free/main/install.ps1 -OutFile install.ps1
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Instala WSL2 con Ubuntu 24.04 si no lo tienes (puede pedir reinicio y crear un usuario; después
vuelve a ejecutarlo), y dentro clona el repo e instala Docker, kind, kubectl, helm y kubeseal. Si ya
usas Docker Desktop con la integración WSL activada, usa ese. Con `-Check` solo diagnostica.

Todo se usa desde la terminal de **Ubuntu**, no desde PowerShell:

```bash
source ~/breakthepod-free/.venv/bin/activate
btp list
```

Si cierras todas las terminales de Ubuntu, Windows apaga WSL y el clúster se para. Al volver,
ejecuta `btp resume`.

Tus ficheros de trabajo están dentro de Ubuntu (`~/.btp/work`); `explorer.exe .` abre la carpeta
actual en Windows. Si ya tienes WSL con Ubuntu 24.04, o usas Ubuntu directamente, basta con clonar
el repo en tu carpeta personal y ejecutar `./install.sh`.

Con menos de 16 GB, WSL puede quedarse corto: crea `%UserProfile%\.wslconfig` con esto y ejecuta
`wsl --shutdown`.

```ini
[wsl2]
memory=8GB
```

## Cómo se usa

```bash
btp list
btp start 00-01
btp check
```

Si te atascas, `btp hint` da una pista (resta 5 XP) y `btp hint-ai` te hace preguntas
sobre lo que ve en el clúster (son reglas fijas, no hay ningún modelo detrás). Con
`btp solution --force` ves la solución.

También hay `show` (releer el enunciado), `restart` (empezar el reto de cero, se pierde lo que
llevaras), `reset`, `pause`, `resume`, `status`, `badges`, `review <ruta>` para revisar tus
manifiestos y `ui`, un panel web en http://localhost:9095. `btp --help` los explica.

Cada nivel se abre al completar 6 de los 8 retos del anterior.

## Idioma

`btp lang en` pasa los retos, la CLI y el panel a inglés; `btp lang es` vuelve al español.
En el panel hay también un selector.

## Qué no es

No es un curso ni un simulador de examen. Sirve para practicar parte de lo que entra en CKA,
CKAD y CKS, pero no lo cubre todo y no es material oficial. No hay retos de almacenamiento,
scheduling, escalado, observabilidad ni GitOps. En Windows solo funciona dentro de
WSL2, y en Mac Intel no lo he probado.

## Si algo no va

El check dice que no existe algo que tú estás viendo: casi seguro lo has creado en otro clúster.

```bash
kubectl config use-context kind-btp
```

`command not found: btp`: falta `source .venv/bin/activate`.

Docker no responde: en Mac, abre OrbStack; en Ubuntu/WSL, `sudo systemctl start docker`.

`bad interpreter` o errores con `\r` en Windows: has clonado el repo desde Windows. Clónalo dentro
de Ubuntu.

Pods en `Pending` sin motivo: te has quedado sin memoria. Limpia retos viejos con
`btp reset <id>` o sube la memoria en OrbStack.

Para empezar con un clúster nuevo, `make down` y `make up`.

## Desinstalar

```bash
btp reset --all
make down
rm -rf ~/.btp   # esto borra tu progreso
```

Lo instalado con Homebrew (o en Ubuntu) se queda.

## Licencia

Gratis para aprender por tu cuenta. No es código abierto: no se puede redistribuir, vender ni
usar en cursos o empresas sin permiso. Los detalles, en [LICENSE](LICENSE).

No tiene relación con la CNCF, la Linux Foundation ni los proyectos que usa.
