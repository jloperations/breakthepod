"""Insignias sin clúster: se ganan con el progreso, se anuncian una vez y no se pierden."""
import os, sys, tempfile, time
from pathlib import Path
os.environ["K8SLAB_HOME"] = tempfile.mkdtemp()   # no tocar el progreso real
R = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(R / "cli")]
from k8slab import badges as B, engine as E


def done(cid, seconds, hints=0):
    now = time.time()
    with E.db() as d:
        d.execute("insert or replace into progress(id,status,xp,hints,started_at,done_at) values(?,'done',20,?,?,?)",
                  (cid, hints, now - seconds, now))


def earned(items):
    return {b["id"] for b in items if b["earned_at"]}


items, new = B.update()
assert not earned(items) and not new

done("00-01", seconds=1)                # check sin start: no cuenta como rápido
items, new = B.update()
assert earned(items) == {"first"} and [b["id"] for b in new] == ["first"]
assert B.update()[1] == []              # solo se anuncia una vez
assert next(b for b in items if b["id"] == "level-0")["have"] == 1

done("00-02", seconds=60)               # menos de la mitad del tiempo estimado
assert "fast" in earned(B.update()[0])

for c in E.all_challenges():
    if c["level"] == 0:
        done(c.id, seconds=100_000, hints=1)
items, new = B.update()
assert {"level-0", "xp-100"} <= earned(items) and "no-hints" not in earned(items)


E.start("00-01")                        # rehacer un reto no quita insignias
assert "level-0" in earned(B.update()[0])
print("ok test_badges")
