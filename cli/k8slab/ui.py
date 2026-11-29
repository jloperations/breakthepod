"""Dashboard web local. Lee del motor; las acciones ejecutan la propia CLI como subproceso."""
import json, os, subprocess, sys, threading, time
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from markdown_it import MarkdownIt

from . import badges as B
from . import engine as E
from .engine import tr

PORT = 9095
PAGE = Path(__file__).with_name("ui.html")
CHALLENGE_ACTIONS = {"start", "check", "hint", "solution", "restart", "reset"}
# ponytail: un único trabajo global; los comandos lanzados desde la terminal no se bloquean
job = {"cmd": "", "output": "", "code": 0}
lock = threading.Lock()


def render(md):
    return MarkdownIt("js-default").render(md)   # js-default: sin HTML crudo


def cluster_state():
    try:
        r = subprocess.run(["docker", "ps", "-a", "--filter", f"label=io.x-k8s.kind.cluster={E.CLUSTER}",
                            "--format", "{{.State}}"], capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return "docker apagado"
    if r.returncode:
        return "docker apagado"
    states = r.stdout.split()
    if not states:
        return "no existe"
    return "activo" if "running" in states else "pausado"


def _missing(level, chals, done):
    """Retos del nivel anterior que faltan para desbloquear este (0 = desbloqueado)."""
    prev = [c.id for c in chals if c["level"] == level - 1]
    extra = [i for i in prev if i not in done]
    return next((k for k in range(len(extra) + 1)
                 if E.level_unlocked(level, chals, done | set(extra[:k]))), len(extra))


def state():
    xp, done = E.totals()
    chals = E.all_challenges()
    missing = {n: _missing(n, chals, done) for n in {c["level"] for c in chals}}
    return {
        "lang": E.lang(), "cluster": cluster_state(), "xp": xp, "level": E.level_for_xp(xp), "active": E.kv_get("active") or "",
        "badges": B.update()[0],
        "challenges": [{"id": c.id, "title": c["title"], "level": c["level"], "group": c.path.parent.name,
                        "type": c["type"], "difficulty": c["difficulty"], "xp": c["xp"], "certs": c["certs"] or [],
                        "minutes": c["estimated_minutes"], "done": c.id in done, "locked": missing[c["level"]] > 0, "missing": missing[c["level"]],
                        "hints": (E.row(c.id) or {}).get("hints", 0)} for c in chals],
    }


def argv(req):
    """Petición -> argumentos de la CLI. Lista cerrada; ValueError si algo no encaja."""
    action = req.get("action")
    if action in CHALLENGE_ACTIONS:
        cid = req.get("id")
        if cid not in {c.id for c in E.all_challenges()}:
            raise ValueError(tr("reto desconocido", "unknown challenge"))
        return [action, cid] + (["--force"] if action == "solution" and req.get("force") else [])
    raise ValueError(tr("acción desconocida", "unknown action"))


def _run(args):
    env = {**os.environ, "PYTHONUNBUFFERED": "1", "COLUMNS": "100",
           "PYTHONPATH": os.pathsep.join(filter(None, [str(PAGE.parents[1]), 
                                                       os.environ.get("PYTHONPATH")]))}
    try:
        p = subprocess.Popen([sys.executable, "-m", "k8slab.main", *args], stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, text=True, errors="replace", env=env)
        for line in p.stdout:
            job["output"] += line
        job["code"] = p.wait()
    except Exception as e:
        job["output"] += f"{e}\n"
        job["code"] = 1


def launch(args):
    """False si ya hay un comando en curso."""
    with lock:
        if job["code"] is None:
            return False
        job.update(cmd="k8slab " + " ".join(args), output="", code=None, started=time.time())
    threading.Thread(target=_run, args=(args,), daemon=True).start()
    return True


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype="application/json"):
        data = (body if isinstance(body, str) else json.dumps(body)).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _local(self):   # contra DNS rebinding
        port = self.server.server_address[1]
        if self.headers.get("Host") in (f"localhost:{port}", f"127.0.0.1:{port}"):
            return True
        self._send(403, {"error": tr("host no permitido", "host not allowed")})
        return False

    def do_GET(self):
        if not self._local():
            return
        if self.path == "/":
            return self._send(200, PAGE.read_text(), "text/html")
        if self.path == "/api/state":
            return self._send(200, state())
        if self.path == "/api/job":
            return self._send(200, dict(job))
        if self.path.startswith("/api/challenge/"):
            try:
                c = E.get(self.path.rsplit("/", 1)[1])
            except KeyError:
                return self._send(404, {"error": tr("no existe", "not found")})
            return self._send(200, {"html": render(c.text("README"))})
        self._send(404, {"error": tr("no existe", "not found")})

    def do_POST(self):
        if not self._local():
            return
        if not self.headers.get("X-K8slab"):   # otra web no puede ponerla sin preflight, que no atendemos
            return self._send(403, {"error": tr("falta cabecera", "missing header")})
        if self.path == "/api/stop":
            if job["code"] is None:
                return self._send(409, {"error": tr("hay un comando en curso", "a command is running") + f": {job['cmd']}"})
            self._send(200, {"ok": True})
            return threading.Thread(target=self.server.shutdown).start()
        if self.path in ("/api/lang/es", "/api/lang/en"):
            E.kv_set("lang", self.path[-2:])
            os.environ.pop("K8SLAB_LANG", None)   # lo elegido en el panel manda
            return self._send(200, {"ok": True})
        if self.path != "/api/run":
            return self._send(404, {"error": tr("no existe", "not found")})
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if not 0 < n < 4096:
                raise ValueError(tr("cuerpo inválido", "invalid body"))
            args = argv(json.loads(self.rfile.read(n)))
        except (ValueError, TypeError, AttributeError) as e:
            return self._send(400, {"error": str(e)})
        if not launch(args):
            return self._send(409, {"error": tr("ya hay un comando en curso", "a command is already running")})
        self._send(202, {"ok": True})


def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def _request(port, method, path):
    """(código, JSON) del servidor local, o None si no hay nadie o no es un k8slab ui."""
    c = HTTPConnection("127.0.0.1", port, timeout=3)
    try:
        c.request(method, path, headers={"X-K8slab": "1"})
        r = c.getresponse()
        return r.status, json.loads(r.read())
    except (OSError, ValueError):
        return None
    finally:
        c.close()


def alive(port=PORT):
    r = _request(port, "GET", "/api/job")
    return bool(r and "cmd" in r[1])


def start_background(port=PORT):
    """Arranca el servidor desligado del terminal. Devuelve None o el texto del error."""
    E.HOME.mkdir(parents=True, exist_ok=True)
    log = E.HOME / "ui.log"
    with log.open("w") as out:
        p = subprocess.Popen([sys.executable, "-m", "k8slab.main", "ui", "--foreground", "--no-browser",
                              "--port", str(port)], stdin=subprocess.DEVNULL, stdout=out, stderr=out,
                             start_new_session=True)   # sobrevive a Ctrl-C y al cierre de la shell
    for _ in range(100):
        if p.poll() is not None:
            break
        if alive(port):
            return None
        time.sleep(0.1)
    p.kill()
    return log.read_text().strip() or tr(f"no respondió; revisa {log}", f"no response; check {log}")


def stop(port=PORT):
    """None si queda parado; si no, el motivo."""
    if not alive(port):
        return None
    r = _request(port, "POST", "/api/stop")
    if not r or r[0] != 200:
        return r[1].get("error", tr("no se pudo parar", "could not stop")) if r else tr("no se pudo parar", "could not stop")
    for _ in range(50):
        if not alive(port):
            return None
        time.sleep(0.1)
    return tr("no se detuvo a tiempo", "did not stop in time")
