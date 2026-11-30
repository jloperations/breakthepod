"""Insignias: se calculan del progreso; las ganadas se guardan en kv y no se pierden."""
import json, time

from . import engine as E
from .engine import tr

MIN_SECONDS = 30   # `check` sin `start` registra ~0 s: no es velocidad
NAMES = {"configuracion": "configuración", "operacion": "operación", "gitops": "GitOps"}   # carpetas sin tildes
NAMES_EN = {"contenedores": "containers", "arquitectura": "architecture", "configuracion": "configuration"}


def _goals():
    """(id, icono, nombre, cómo se gana, llevas, necesitas)"""
    chals = {c.id: c for c in E.all_challenges()}
    with E.db() as d:
        rows = d.execute("select id,hints,started_at,paused_total,done_at from progress where status='done'").fetchall()
    done = [(chals[i], h, s, p, f) for i, h, s, p, f in rows if i in chals]
    xp, _ = E.totals()
    fast = sum(1 for c, _, s, p, f in done
               if s and f and MIN_SECONDS <= f - s - (p or 0) <= c["estimated_minutes"] * 30)
    no_hints = sum(1 for _, h, *_ in done if not h)
    trouble = sum(1 for c, *_ in done if c["type"] == "troubleshooting")

    yield "first", "🐣", tr("Primer pod", "First pod"), tr("Supera tu primer reto", "Complete your first challenge"), len(done), 1
    yield "no-hints", "🧠", tr("Sin ayuda", "No help"), tr("Supera 5 retos sin pedir pistas", "Complete 5 challenges without hints"), no_hints, 5
    yield "fast", "⚡", tr("Contrarreloj", "Against the clock"), tr("Supera un reto en menos de la mitad del tiempo estimado",
                                                        "Complete a challenge in under half the estimated time"), fast, 1
    yield "trouble", "🔧", tr("Apagafuegos", "Firefighter"), tr("Supera 5 retos de troubleshooting", "Complete 5 troubleshooting challenges"), trouble, 5
    for n in (100, 500, 1000):
        yield f"xp-{n}", "⭐", f"{n} XP", tr(f"Acumula {n} XP", f"Earn {n} XP"), xp, n
    for level in sorted({c["level"] for c in chals.values()}):
        group = [c for c in chals.values() if c["level"] == level]
        name = group[0].path.parent.name.split("-", 1)[1]
        name = tr(NAMES.get(name), NAMES_EN.get(name)) or name.replace("-", " ")
        yield (f"level-{level}", "🏆", tr("Nivel", "Level") + f" {level}: {name}",
               tr(f"Completa todos los retos del nivel {level}", f"Complete every level {level} challenge"),
               sum(c.id in {d[0].id for d in done} for c in group), len(group))


def update():
    """Devuelve (todas las insignias, las ganadas en esta llamada)."""
    earned = json.loads(E.kv_get("badges") or "{}")
    items, new = [], []
    for bid, icon, name, how, have, need in _goals():
        fresh = bid not in earned and have >= need
        if fresh:
            earned[bid] = time.time()
        b = {"id": bid, "icon": icon, "name": name, "how": how, "need": need,
             "have": need if bid in earned else min(have, need), "earned_at": earned.get(bid)}
        items.append(b)
        if fresh:
            new.append(b)
    if new:
        E.kv_set("badges", json.dumps(earned))
    return items, new
