"""Motor: carga retos, ejecuta setup/check/solution, persiste progreso."""
import importlib.util, os, shutil, sqlite3, subprocess, time
from pathlib import Path
import yaml

ROOT = Path(os.environ.get("BTP_ROOT") or Path(__file__).resolve().parents[2])
HOME = Path(os.environ.get("BTP_HOME") or Path.home() / ".btp")
CLUSTER = "btp"
OLD_HOME = ".k8" + "slab"
CONTEXT = f"kind-{CLUSTER}"
PROTECTED_NS = {"shoplab", "monitoring", "kube-system", "kube-public", "kube-node-lease", "default", "metallb-system", "cert-manager", "keda", "kyverno", "cnpg-system"}
HINT_PENALTY = 5
UNLOCK_RATIO = 0.7
LANGS = ("es", "en")


# ---------- retos ----------
class Challenge:
    def __init__(self, path: Path):
        self.path = path
        self.meta = yaml.safe_load((path / "challenge.yaml").read_text())
        self.id = self.meta["id"]

    def __getitem__(self, k):
        if lang() == "en" and f"{k}_en" in self.meta:
            return self.meta[f"{k}_en"]
        return self.meta.get(k)

    def text(self, name):
        """Contenido de name.md en el idioma activo (si no hay traducción, el español)."""
        en = self.path / f"{name}.en.md"
        return (en if lang() == "en" and en.exists() else self.path / f"{name}.md").read_text()

    def script(self, name):
        for ext in (".sh", ".py"):
            if (self.path / (name + ext)).exists():
                return self.path / (name + ext)

    def run(self, name, check=True):
        s = self.script(name)
        if not s:
            return 0
        cmd = ["bash", str(s)] if s.suffix == ".sh" else ["python3", str(s)]
        work = HOME / "work" / self.id
        work.mkdir(parents=True, exist_ok=True)
        env = {**os.environ, "KUBECONFIG_CONTEXT": CONTEXT, "WORK": str(work), "BTP_ROOT": str(ROOT)}
        return subprocess.run(cmd, cwd=self.path, env=env, check=check).returncode

    def check(self):
        """Devuelve lista de (ok, mensaje)."""
        from .kube import Kube
        spec = importlib.util.spec_from_file_location(f"check_{self.id}", self.path / "check.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        try:
            return mod.check(Kube())
        except Exception as e:  # el clúster no responde, ns inexistente...
            return [(False, tr(f"Error al validar: {e}", f"Validation error: {e}"))]

    def hints(self):
        text = self.text("hints")
        return [p.strip() for p in text.split("## ")[1:]]

    def reset(self):
        self.run("cleanup", check=False)   # antes: p. ej. borrar Applications de Argo que recrearían el namespace
        for ns in self["namespaces"] or []:
            if ns in PROTECTED_NS:   # nunca borrar la plataforma ni ShopLab
                continue
            subprocess.run(["kubectl", "--context", CONTEXT, "delete", "ns", ns,
                            "--ignore-not-found", "--wait=true"], check=False,
                           stdout=subprocess.DEVNULL)
        self.run("cleanup", check=False)


def all_challenges():
    return sorted((Challenge(p.parent) for p in ROOT.glob("challenges/*/*/challenge.yaml")),
                  key=lambda c: c.id)


def get(cid):
    for c in all_challenges():
        if c.id == cid:
            return c
    raise KeyError(cid)


# ---------- estado (fuera del clúster) ----------
def migrate(old, new):
    """Copia el progreso de cuando el proyecto se llamaba de otra forma."""
    if (old / "state.db").exists() and not new.exists():
        shutil.copytree(old, new)


def db():
    if not os.environ.get("BTP_HOME"):
        migrate(Path.home() / OLD_HOME, HOME)
    HOME.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(HOME / "state.db")
    con.executescript("""
    create table if not exists progress(id text primary key, status text, xp integer default 0,
        hints integer default 0, started_at real, paused_total real default 0, done_at real);
    create table if not exists kv(k text primary key, v text);""")
    return con


def kv_get(k, default=None):
    r = db().execute("select v from kv where k=?", (k,)).fetchone()
    return r[0] if r else default


def kv_set(k, v):
    with db() as con:
        con.execute("insert or replace into kv values(?,?)", (k, v))


def row(cid):
    r = db().execute("select status,xp,hints,started_at,paused_total from progress where id=?", (cid,)).fetchone()
    return dict(zip(("status", "xp", "hints", "started_at", "paused_total"), r)) if r else None


def start(cid):
    with db() as con:
        con.execute("insert into progress(id,status,started_at) values(?, 'active', ?) "
                    "on conflict(id) do update set status='active', started_at=?, hints=0, paused_total=0",
                    (cid, time.time(), time.time()))
    kv_set("active", cid)


def add_hint(cid):
    with db() as con:
        con.execute("update progress set hints=hints+1 where id=?", (cid,))
    return row(cid)["hints"]


def complete(c: Challenge):
    r = row(c.id)
    gained = max(0, c["xp"] - HINT_PENALTY * r["hints"])
    if r["status"] != "done":
        with db() as con:
            con.execute("update progress set status='done', xp=?, done_at=? where id=?",
                        (gained, time.time(), c.id))
        return gained
    return 0


def totals():
    con = db()
    xp = con.execute("select coalesce(sum(xp),0) from progress where status='done'").fetchone()[0]
    done = {r[0] for r in con.execute("select id from progress where status='done'")}
    return xp, done


def level_unlocked(level, chals, done):
    prev = [c for c in chals if c["level"] == level - 1]
    if not prev:
        return True
    return sum(c.id in done for c in prev) / len(prev) >= UNLOCK_RATIO


def level_for_xp(xp):
    return xp // 100 + 1


# ---------- idioma ----------
def lang():
    v = os.environ.get("BTP_LANG") or kv_get("lang")
    return v if v in LANGS else "es"


def tr(es, en):
    return en if lang() == "en" else es


# ---------- ciclo de vida del clúster ----------
def nodes():
    out = subprocess.run(["docker", "ps", "-a", "--filter", f"label=io.x-k8s.kind.cluster={CLUSTER}",
                          "--format", "{{.Names}}"], capture_output=True, text=True).stdout
    return out.split()
