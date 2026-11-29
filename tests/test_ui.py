"""`k8slab ui` sin clúster: catálogo, rechazos de seguridad, comando único y Markdown sin HTML crudo."""
import json, os, sys, tempfile, threading, time
from http.client import HTTPConnection
from pathlib import Path
os.environ["K8SLAB_HOME"] = tempfile.mkdtemp()   # no tocar el progreso real
R = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(R / "cli")]
from k8slab import ui

srv = ui.make_server(0)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()


def req(method, path, body=None, headers=None):
    c = HTTPConnection("127.0.0.1", port, timeout=30)
    c.request(method, path, json.dumps(body) if body is not None else None, headers or {})
    r = c.getresponse()
    return r.status, r.read().decode()


def post(body, headers={"X-K8slab": "1"}):
    return req("POST", "/api/run", body, headers)[0]


code, page = req("GET", "/")
assert code == 200 and "k8slab" in page
state = json.loads(req("GET", "/api/state")[1])
first = next(c for c in state["challenges"] if c["id"] == "01-01")
assert state["xp"] == 0 and first["title"] and not first["done"]
assert state["badges"] and not any(b["earned_at"] for b in state["badges"])
assert first["missing"] == 6 and first["locked"]        # 70 % de los 8 retos del nivel 0
assert next(c for c in state["challenges"] if c["id"] == "00-01")["missing"] == 0
code, body = req("GET", "/api/challenge/01-01")
assert code == 200 and "<h" in json.loads(body)["html"]
assert req("GET", "/api/challenge/../../x")[0] == 404
assert req("POST", "/api/lang/en")[0] == 403                       # sin cabecera no se cambia
assert req("POST", "/api/lang/en", headers={"X-K8slab": "1"})[0] == 200
assert json.loads(req("GET", "/api/state")[1])["lang"] == "en"
assert req("POST", "/api/lang/es", headers={"X-K8slab": "1"})[0] == 200
assert "<script>" not in ui.render("<script>alert(1)</script>")

assert req("GET", "/api/state", headers={"Host": "evil.example"})[0] == 403
assert post({"action": "check", "id": "01-01"}, headers={}) == 403
assert post({"action": "reset --all"}) == 400
assert post({"action": "check", "id": "99-99"}) == 400
assert post({"action": "check"}) == 400

assert ui.argv({"action": "solution", "id": "01-01", "force": True}) == ["solution", "01-01", "--force"]

# un solo comando a la vez; `hint` solo toca la base de datos temporal
assert post({"action": "hint", "id": "01-01"}) == 202
assert post({"action": "hint", "id": "01-01"}) == 409
for _ in range(200):
    job = json.loads(req("GET", "/api/job")[1])
    if job["code"] is not None:
        break
    time.sleep(0.1)
assert job["code"] == 0 and "Pista 1/" in job["output"], job

srv.shutdown()
srv.server_close()

# segundo plano: arranca, devuelve el control, no se duplica y se para
import socket, subprocess
with socket.socket() as s:
    s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]
cli = lambda *a: subprocess.run([sys.executable, "-m", "k8slab.main", "ui", "--port", str(p), "--no-browser", *a],
                                capture_output=True, text=True, timeout=30)
assert not ui.alive(p)
try:
    r = cli(); assert r.returncode == 0 and ui.alive(p), r.stdout + r.stderr
    r = cli(); assert r.returncode == 0 and "Ya está" in r.stdout, r.stdout
finally:
    r = cli("--stop")
assert r.returncode == 0 and not ui.alive(p), r.stdout
assert cli("--stop").returncode == 0                      # parar lo ya parado no es un error
print("ok test_ui")
