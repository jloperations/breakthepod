import platform, shutil, subprocess, time
from pathlib import Path
import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.table import Table

from . import badges as B
from . import engine as E
from .engine import tr

app = typer.Typer(help=tr("k8slab — laboratorio gamificado de Kubernetes", "k8slab — gamified Kubernetes lab"), no_args_is_help=True)
con = Console()


def _open(url):
    """En WSL no hay navegador Linux: se abre el de Windows."""
    if "microsoft" in platform.uname().release.lower() and shutil.which("explorer.exe"):
        subprocess.run(["explorer.exe", url], check=False)   # devuelve 1 aunque vaya bien
    else:
        import webbrowser
        webbrowser.open(url)


def _id(cid):
    cid = cid or E.kv_get("active")
    if not cid:
        con.print(tr("[red]Indica el ID del reto o inicia uno con `k8slab start <id>`.[/]",
                     "[red]Pass a challenge ID or start one with `k8slab start <id>`.[/]"))
        raise typer.Exit(1)
    return cid


def _envs():
    return set(filter(None, (E.kv_get("envs") or "").split(",")))


def _mark(cid, on=True):
    e = _envs()
    e.add(cid) if on else e.discard(cid)
    E.kv_set("envs", ",".join(sorted(e)))


def _exists(c):
    """¿El entorno del reto ya está creado? Marca local + namespaces vivos en el clúster."""
    if c.id not in _envs():
        return False
    for ns in c["namespaces"] or []:
        r = subprocess.run(["kubectl", "--context", E.CONTEXT, "get", "ns", ns], capture_output=True)
        if r.returncode != 0:
            return False
    return True


def _prepare(c):
    c.reset()
    c.run("setup")
    _mark(c.id)


def _show(c):
    con.print(Markdown(c.text("README")))
    con.print(tr(f"\n[dim]Tiempo estimado: {c['estimated_minutes']} min · {c['xp']} XP · `k8slab check` al terminar[/]",
                 f"\n[dim]Estimated time: {c['estimated_minutes']} min · {c['xp']} XP · run `k8slab check` when done[/]"))


def _announce():
    for b in B.update()[1]:
        con.print(tr("🏅 Nueva insignia", "🏅 New badge") + f": [bold]{b['icon']} {b['name']}[/] ({b['how'].lower()})")


def _chal(cid):
    try:
        return E.get(cid)
    except KeyError:
        con.print(tr(f"[red]Reto {cid} no existe[/] (usa `k8slab list`)",
                     f"[red]Challenge {cid} does not exist[/] (see `k8slab list`)"))
        raise typer.Exit(1)


@app.command("lang")
def lang_(code: str = typer.Argument(None, help="es | en")):
    """Cambia el idioma / change language: es, en."""
    if code:
        if code not in E.LANGS:
            con.print("[red]es | en[/]")
            raise typer.Exit(1)
        E.kv_set("lang", code)
    con.print(tr("Idioma: español", "Language: English"))


@app.command(help=tr("Estado del clúster, nivel, XP y retos completados.", "Cluster status, level, XP and completed challenges."))
def status():
    xp, done = E.totals()
    ch = E.all_challenges()
    nodes = E.nodes()
    running = subprocess.run(["docker", "ps", "-q", "--filter", f"label=io.x-k8s.kind.cluster={E.CLUSTER}"],
                             capture_output=True, text=True).stdout.split()
    state = (tr("pausado", "paused") if nodes and not running else
             tr("activo", "running") if nodes else tr("no existe", "not created"))
    con.print(tr("Clúster", "Cluster") + f": [bold]{state}[/] ({len(running)}/{len(nodes)} " + tr("nodos", "nodes") + ")")
    con.print(tr("Nivel de jugador", "Player level") + f": [bold]{E.level_for_xp(xp)}[/]  XP: [bold]{xp}[/]  " +
              tr("Retos", "Challenges") + f": {len(done)}/{len(ch)}")
    active = E.kv_get("active")
    if active:
        con.print(tr("Reto activo", "Active challenge") + f": [cyan]{active}[/]")
    if E.kv_get("paused"):
        con.print(tr("[yellow]Lab en pausa (`k8slab resume`)[/]", "[yellow]Lab paused (`k8slab resume`)[/]"))


@app.command("list", help=tr("Lista retos.", "List challenges."))
def list_(level: int = typer.Option(None, "--level"), cert: str = typer.Option(None, "--cert")):
    xp, done = E.totals()
    ch = E.all_challenges()
    t = Table("ID", tr("Título", "Title"), tr("Nv", "Lv"), tr("Tipo", "Type"), "Dif.", "XP", "Certs", tr("Estado", "Status"))
    for c in ch:
        if level is not None and c["level"] != level:
            continue
        if cert and cert.upper() not in c["certs"]:
            continue
        locked = not E.level_unlocked(c["level"], ch, done)
        st = "✔" if c.id in done else ("🔒" if locked else "")
        t.add_row(c.id, c["title"], str(c["level"]), c["type"], c["difficulty"], str(c["xp"]),
                  ",".join(c["certs"]), st)
    con.print(t)


@app.command(help=tr("Prepara el reto (rompe/prepara el clúster) y muestra el enunciado.",
                  "Set up the challenge (breaks/prepares the cluster) and show the task."))
def start(cid: str):
    c = _chal(cid)
    _, done = E.totals()
    if not E.level_unlocked(c["level"], E.all_challenges(), done):
        con.print(tr("[red]Nivel bloqueado: completa ~70 % del anterior.[/]",
                     "[red]Level locked: complete ~70% of the previous one.[/]"))
        raise typer.Exit(1)
    if _exists(c):
        E.kv_set("active", cid)
        _show(c)
        con.print(tr(f"\n[yellow]El entorno de {cid} ya está creado: no lo recreo (conservas tu trabajo, pistas y tiempo).[/]\n"
                     f"[dim]Si quieres empezar de cero: `k8slab restart {cid}`.[/]",
                     f"\n[yellow]The environment for {cid} already exists: not recreating it (your work, hints and time are kept).[/]\n"
                     f"[dim]To start from scratch: `k8slab restart {cid}`.[/]"))
        return
    _prepare(c)
    E.start(cid)
    _show(c)


@app.command(help=tr("Recrea el entorno del reto desde cero (conserva pistas usadas y tiempo). Sin ID: el activo.",
                  "Recreate the challenge from scratch (keeps used hints and time). No ID: the active one."))
def restart(cid: str = typer.Argument(None)):
    c = _chal(_id(cid))
    _prepare(c)
    if E.row(c.id):
        E.kv_set("active", c.id)
    else:
        E.start(c.id)
    con.print(tr(f"[green]✔ {c.id} reiniciado.[/]\n", f"[green]✔ {c.id} restarted.[/]\n"))
    _show(c)


@app.command(help=tr("Muestra el enunciado (sin preparar ni tocar el clúster). Sin ID: el reto activo.",
                  "Show the task (without touching the cluster). No ID: the active challenge."))
def show(cid: str = typer.Argument(None)):
    c = _chal(_id(cid))
    con.print(Markdown(c.text("README")))


@app.command(help=tr("Valida el estado del clúster.", "Validate your solution against the cluster."))
def check(cid: str = typer.Argument(None)):
    cid = _id(cid)
    c = _chal(cid)
    cur = subprocess.run(["kubectl", "config", "current-context"], capture_output=True, text=True).stdout.strip()
    if cur != E.CONTEXT:
        con.print(tr(f"[yellow]⚠ tu kubectl apunta a `{cur or 'ninguno'}`, pero se valida en `{E.CONTEXT}`. "
                     f"Cámbialo: kubectl config use-context {E.CONTEXT}[/]",
                     f"[yellow]⚠ your kubectl points to `{cur or 'none'}`, but validation runs on `{E.CONTEXT}`. "
                     f"Switch: kubectl config use-context {E.CONTEXT}[/]"))
    res = c.check()
    for ok, msg in res:
        con.print(("[green]✔[/] " if ok else "[red]✘[/] ") + msg)
    if all(ok for ok, _ in res):
        if not E.row(cid):
            E.start(cid)
        gained = E.complete(c)
        con.print(tr("[bold green]¡Reto superado![/]", "[bold green]Challenge completed![/]") + f" +{gained} XP")
        if E.kv_get("active") == cid:
            E.kv_set("active", "")
        _announce()
    else:
        raise typer.Exit(1)


@app.command(help=tr("Insignias ganadas y pendientes.", "Earned and pending badges."))
def badges():
    t = Table("", tr("Insignia", "Badge"), tr("Cómo se gana", "How to earn it"), tr("Progreso", "Progress"))
    for b in B.update()[0]:
        t.add_row(b["icon"] if b["earned_at"] else "🔒", b["name"], b["how"],
                  "✔" if b["earned_at"] else f"{b['have']}/{b['need']}")
    con.print(t)


@app.command(help=tr("Siguiente pista (cada una resta 5 XP).", "Next hint (each one costs 5 XP)."))
def hint(cid: str = typer.Argument(None)):
    cid = _id(cid)
    c = _chal(cid)
    r = E.row(cid) or {"hints": 0}
    hints = c.hints()
    if r["hints"] >= len(hints):
        con.print(tr("[yellow]No quedan pistas. Usa `k8slab solution`.[/]", "[yellow]No hints left. Use `k8slab solution`.[/]"))
        raise typer.Exit()
    if not E.row(cid):
        E.start(cid)
    n = E.add_hint(cid)
    con.print(Markdown(tr("**Pista", "**Hint") + f" {n}/{len(hints)}** (−{E.HINT_PENALTY} XP)\n\n" + hints[n - 1].split("\n", 1)[-1]))


@app.command("hint-ai", help=tr("Tutor socrático (offline): preguntas guía a partir del estado real del clúster. No resta XP.",
                             "Socratic tutor (offline): guiding questions based on the real cluster state. Costs no XP."))
def hint_ai(cid: str = typer.Argument(None)):
    from . import tutor
    c = _chal(_id(cid))
    for q in tutor.hint_ai(c["namespaces"] or [], 2):
        con.print("🤔 " + q)


@app.command(help=tr("Muestra la solución (tras 3 pistas o --force).", "Show the solution (after 3 hints, or --force)."))
def solution(cid: str = typer.Argument(None), force: bool = typer.Option(False, "--force")):
    cid = _id(cid)
    c = _chal(cid)
    r = E.row(cid) or {"hints": 0}
    if r["hints"] < 3 and not force:
        con.print(tr("[yellow]Pide primero las 3 pistas o usa --force.[/]", "[yellow]Ask for the 3 hints first or use --force.[/]"))
        raise typer.Exit(1)
    con.print(Markdown(c.text("solution")))


@app.command(help=tr("Limpia los recursos del reto (o de todos).", "Clean up a challenge's resources (or all of them)."))
def reset(cid: str = typer.Argument(None), all_: bool = typer.Option(False, "--all")):
    targets = E.all_challenges() if all_ else [_chal(_id(cid))]
    for c in targets:
        c.reset()
        _mark(c.id, False)
    con.print(tr("✔ reset hecho", "✔ reset done"))


@app.command(help=tr("Para los nodos del clúster y congela el temporizador.", "Stop the cluster nodes and freeze the timer."))
def pause():
    ns = E.nodes()
    if not ns:
        con.print(tr("[red]No hay clúster[/]", "[red]No cluster[/]")); raise typer.Exit(1)
    subprocess.run(["docker", "stop", *ns], stdout=subprocess.DEVNULL, check=True)
    E.kv_set("paused", str(time.time()))
    con.print(tr("⏸  Lab en pausa. `k8slab resume` para retomar.", "⏸  Lab paused. `k8slab resume` to continue."))


def _wait_nodes(timeout=300):
    """El apiserver tarda en volver tras `docker start`: reintenta hasta nodos Ready."""
    end = time.time() + timeout
    while time.time() < end:
        r = subprocess.run(["kubectl", "--context", E.CONTEXT, "wait", "--for=condition=Ready",
                            "nodes", "--all", "--timeout=10s"], capture_output=True)
        if r.returncode == 0:
            return
        time.sleep(3)
    raise typer.Exit(1)


@app.command(help=tr("Arranca los nodos, espera Ready y retoma el reto.", "Start the nodes, wait for Ready and resume the challenge."))
def resume(rebuild: bool = typer.Option(False, "--rebuild", help=tr("Recrea el clúster desde cero", "Rebuild the cluster from scratch"))):
    if rebuild:
        con.print(tr("[yellow]Se perderán los cambios a medias del reto activo.[/]",
                     "[yellow]Unfinished changes in the active challenge will be lost.[/]"))
        subprocess.run(["bash", str(E.ROOT / "scripts/down.sh")], check=True)
        subprocess.run(["bash", str(E.ROOT / "scripts/up.sh")], check=True)
        E.kv_set("envs", "")
        active = E.kv_get("active")
        if active:
            E.get(active).run("setup")
            _mark(active)
    else:
        subprocess.run(["docker", "start", *E.nodes()], stdout=subprocess.DEVNULL, check=True)
        subprocess.run(["docker", "start", "k8slab-registry"], stdout=subprocess.DEVNULL, check=False)
        _wait_nodes()
    p = E.kv_get("paused")
    active = E.kv_get("active")
    if p and active:  # el tiempo en pausa no cuenta
        with E.db() as d:
            d.execute("update progress set paused_total=paused_total+? where id=?",
                      (time.time() - float(p), active))
    E.kv_set("paused", "")
    con.print(tr("▶  Lab reanudado.", "▶  Lab resumed."))


@app.command(help=tr("Dashboard web local (solo 127.0.0.1), en segundo plano.", "Local web dashboard (127.0.0.1 only), in background."))
def ui(port: int = typer.Option(9095, "--port"), browser: bool = typer.Option(True, "--browser/--no-browser"),
       stop: bool = typer.Option(False, "--stop", help=tr("Para el dashboard", "Stop the dashboard")),
       foreground: bool = typer.Option(False, "--foreground", help=tr("No lo deja en segundo plano (Ctrl-C para salir)", "Do not run in background (Ctrl-C to quit)"))):
    from . import ui as web
    url = f"http://localhost:{port}"
    if stop:
        error = web.stop(port)
        con.print(f"[red]{error}[/]" if error else tr("✔ dashboard parado", "✔ dashboard stopped"))
        raise typer.Exit(1 if error else 0)
    if foreground:
        try:
            srv = web.make_server(port)
        except OSError as e:
            con.print(tr(f"[red]No se puede abrir el puerto {port}: {e.strerror}. Prueba --port.[/]",
                         f"[red]Cannot open port {port}: {e.strerror}. Try --port.[/]"))
            raise typer.Exit(1)
        con.print(tr(f"k8slab UI en {url} (Ctrl-C para salir)", f"k8slab UI at {url} (Ctrl-C to quit)"))
        if browser:
            _open(url)
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass
        return
    if web.alive(port):
        con.print(tr("Ya está en marcha en", "Already running at") + f" [bold]{url}[/]")
    else:
        error = web.start_background(port)
        if error:
            con.print(tr(f"[red]No se pudo arrancar: {error}[/]", f"[red]Could not start: {error}[/]"))
            raise typer.Exit(1)
        con.print(tr(f"k8slab UI en [bold]{url}[/] (segundo plano; `k8slab ui --stop` para pararlo)",
                     f"k8slab UI at [bold]{url}[/] (background; `k8slab ui --stop` to stop it)"))
    if browser:
        _open(url)


# ---------- review ----------
@app.command(help=tr("Revisa manifests / chart Helm como un reviewer senior (reglas deterministas).",
                  "Review manifests / Helm chart like a senior reviewer (deterministic rules)."))
def review(path: str):
    from . import review as rv
    raise typer.Exit(rv.run(path))


if __name__ == "__main__":
    app()
