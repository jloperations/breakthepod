import subprocess, time
from pathlib import Path
import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.table import Table

from . import badges as B
from . import engine as E

app = typer.Typer(help="k8slab — laboratorio gamificado de Kubernetes", no_args_is_help=True)
con = Console()


def _id(cid):
    cid = cid or E.kv_get("active")
    if not cid:
        con.print("[red]Indica el ID del reto o inicia uno con `k8slab start <id>`.[/]")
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
    con.print(Markdown((c.path / "README.md").read_text()))
    con.print(f"\n[dim]Tiempo estimado: {c['estimated_minutes']} min · {c['xp']} XP · `k8slab check` al terminar[/]")


def _announce():
    for b in B.update()[1]:
        con.print(f"🏅 Nueva insignia: [bold]{b['icon']} {b['name']}[/] ({b['how'].lower()})")


def _chal(cid):
    try:
        return E.get(cid)
    except KeyError:
        con.print(f"[red]Reto {cid} no existe[/] (usa `k8slab list`)")
        raise typer.Exit(1)


@app.command()
def status():
    """Estado del clúster, nivel, XP y retos completados."""
    xp, done = E.totals()
    ch = E.all_challenges()
    nodes = E.nodes()
    running = subprocess.run(["docker", "ps", "-q", "--filter", f"label=io.x-k8s.kind.cluster={E.CLUSTER}"],
                             capture_output=True, text=True).stdout.split()
    state = "pausado" if nodes and not running else ("activo" if nodes else "no existe")
    con.print(f"Clúster: [bold]{state}[/] ({len(running)}/{len(nodes)} nodos)")
    con.print(f"Nivel de jugador: [bold]{E.level_for_xp(xp)}[/]  XP: [bold]{xp}[/]  Retos: {len(done)}/{len(ch)}")
    active = E.kv_get("active")
    if active:
        con.print(f"Reto activo: [cyan]{active}[/]")
    if E.kv_get("paused"):
        con.print("[yellow]Lab en pausa (`k8slab resume`)[/]")


@app.command("list")
def list_(level: int = typer.Option(None, "--level"), cert: str = typer.Option(None, "--cert")):
    """Lista retos."""
    xp, done = E.totals()
    ch = E.all_challenges()
    t = Table("ID", "Título", "Nv", "Tipo", "Dif.", "XP", "Certs", "Estado")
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


@app.command()
def start(cid: str):
    """Prepara el reto (rompe/prepara el clúster) y muestra el enunciado."""
    c = _chal(cid)
    _, done = E.totals()
    if not E.level_unlocked(c["level"], E.all_challenges(), done):
        con.print("[red]Nivel bloqueado: completa ~70 % del anterior.[/]")
        raise typer.Exit(1)
    if _exists(c):
        E.kv_set("active", cid)
        _show(c)
        con.print(f"\n[yellow]El entorno de {cid} ya está creado: no lo recreo (conservas tu trabajo, pistas y tiempo).[/]\n"
                  f"[dim]Si quieres empezar de cero: `k8slab restart {cid}`.[/]")
        return
    _prepare(c)
    E.start(cid)
    _show(c)


@app.command()
def restart(cid: str = typer.Argument(None)):
    """Recrea el entorno del reto desde cero (conserva pistas usadas y tiempo). Sin ID: el activo."""
    c = _chal(_id(cid))
    _prepare(c)
    if E.row(c.id):
        E.kv_set("active", c.id)
    else:
        E.start(c.id)
    con.print(f"[green]✔ {c.id} reiniciado.[/]\n")
    _show(c)


@app.command()
def show(cid: str = typer.Argument(None)):
    """Muestra el enunciado (sin preparar ni tocar el clúster). Sin ID: el reto activo."""
    c = _chal(_id(cid))
    con.print(Markdown((c.path / "README.md").read_text()))


@app.command()
def check(cid: str = typer.Argument(None)):
    """Valida el estado del clúster."""
    cid = _id(cid)
    c = _chal(cid)
    cur = subprocess.run(["kubectl", "config", "current-context"], capture_output=True, text=True).stdout.strip()
    if cur != E.CONTEXT:
        con.print(f"[yellow]⚠ tu kubectl apunta a `{cur or 'ninguno'}`, pero se valida en `{E.CONTEXT}`. "
                  f"Cámbialo: kubectl config use-context {E.CONTEXT}[/]")
    res = c.check()
    for ok, msg in res:
        con.print(("[green]✔[/] " if ok else "[red]✘[/] ") + msg)
    if all(ok for ok, _ in res):
        if not E.row(cid):
            E.start(cid)
        gained = E.complete(c)
        con.print(f"[bold green]¡Reto superado![/] +{gained} XP")
        if E.kv_get("active") == cid:
            E.kv_set("active", "")
        _announce()
    else:
        raise typer.Exit(1)


@app.command()
def badges():
    """Insignias ganadas y pendientes."""
    t = Table("", "Insignia", "Cómo se gana", "Progreso")
    for b in B.update()[0]:
        t.add_row(b["icon"] if b["earned_at"] else "🔒", b["name"], b["how"],
                  "✔" if b["earned_at"] else f"{b['have']}/{b['need']}")
    con.print(t)


@app.command()
def hint(cid: str = typer.Argument(None)):
    """Siguiente pista (cada una resta 5 XP)."""
    cid = _id(cid)
    c = _chal(cid)
    r = E.row(cid) or {"hints": 0}
    hints = c.hints()
    if r["hints"] >= len(hints):
        con.print("[yellow]No quedan pistas. Usa `k8slab solution`.[/]")
        raise typer.Exit()
    if not E.row(cid):
        E.start(cid)
    n = E.add_hint(cid)
    con.print(Markdown(f"**Pista {n}/{len(hints)}** (−{E.HINT_PENALTY} XP)\n\n" + hints[n - 1].split("\n", 1)[-1]))


@app.command("hint-ai")
def hint_ai(cid: str = typer.Argument(None)):
    """Tutor socrático (offline): preguntas guía a partir del estado real del clúster. No resta XP."""
    from . import tutor
    c = _chal(_id(cid))
    for q in tutor.hint_ai(c["namespaces"] or [], 2):
        con.print("🤔 " + q)


@app.command()
def solution(cid: str = typer.Argument(None), force: bool = typer.Option(False, "--force")):
    """Muestra la solución (tras 3 pistas o --force)."""
    cid = _id(cid)
    c = _chal(cid)
    r = E.row(cid) or {"hints": 0}
    if r["hints"] < 3 and not force:
        con.print("[yellow]Pide primero las 3 pistas o usa --force.[/]")
        raise typer.Exit(1)
    con.print(Markdown((c.path / "solution.md").read_text()))


@app.command()
def reset(cid: str = typer.Argument(None), all_: bool = typer.Option(False, "--all")):
    """Limpia los recursos del reto (o de todos)."""
    targets = E.all_challenges() if all_ else [_chal(_id(cid))]
    for c in targets:
        c.reset()
        _mark(c.id, False)
    con.print("✔ reset hecho")


@app.command()
def pause():
    """Para los nodos del clúster y congela el temporizador."""
    ns = E.nodes()
    if not ns:
        con.print("[red]No hay clúster[/]"); raise typer.Exit(1)
    subprocess.run(["docker", "stop", *ns], stdout=subprocess.DEVNULL, check=True)
    E.kv_set("paused", str(time.time()))
    con.print("⏸  Lab en pausa. `k8slab resume` para retomar.")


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


@app.command()
def resume(rebuild: bool = typer.Option(False, "--rebuild", help="Recrea el clúster desde cero")):
    """Arranca los nodos, espera Ready y retoma el reto."""
    if rebuild:
        con.print("[yellow]Se perderán los cambios a medias del reto activo.[/]")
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
    con.print("▶  Lab reanudado.")


@app.command()
def ui(port: int = typer.Option(9095, "--port"), browser: bool = typer.Option(True, "--browser/--no-browser"),
       stop: bool = typer.Option(False, "--stop", help="Para el dashboard"),
       foreground: bool = typer.Option(False, "--foreground", help="No lo deja en segundo plano (Ctrl-C para salir)")):
    """Dashboard web local (solo 127.0.0.1), en segundo plano."""
    import webbrowser
    from . import ui as web
    url = f"http://localhost:{port}"
    if stop:
        error = web.stop(port)
        con.print(f"[red]{error}[/]" if error else "✔ dashboard parado")
        raise typer.Exit(1 if error else 0)
    if foreground:
        try:
            srv = web.make_server(port)
        except OSError as e:
            con.print(f"[red]No se puede abrir el puerto {port}: {e.strerror}. Prueba --port.[/]")
            raise typer.Exit(1)
        con.print(f"k8slab UI en {url} (Ctrl-C para salir)")
        if browser:
            webbrowser.open(url)
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass
        return
    if web.alive(port):
        con.print(f"Ya está en marcha en [bold]{url}[/]")
    else:
        error = web.start_background(port)
        if error:
            con.print(f"[red]No se pudo arrancar: {error}[/]")
            raise typer.Exit(1)
        con.print(f"k8slab UI en [bold]{url}[/] (segundo plano; `k8slab ui --stop` para pararlo)")
    if browser:
        webbrowser.open(url)


# ---------- review ----------
@app.command()
def review(path: str):
    """Revisa manifests / chart Helm como un reviewer senior (reglas deterministas)."""
    from . import review as rv
    raise typer.Exit(rv.run(path))


if __name__ == "__main__":
    app()
