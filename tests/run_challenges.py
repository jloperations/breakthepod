"""setup → check (debe FALLAR) → solution.sh → check (debe PASAR) → reset, para cada reto."""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cli"))
from k8slab import engine as E


def passes(c, retries=40):
    for _ in range(retries):  # el estado converge con retraso
        r = c.check()
        if all(ok for ok, _ in r):
            return True, r
        time.sleep(3)
    return False, r


def main(only):
    bad = []
    for c in E.all_challenges():
        if only and c.id not in only:
            continue
        print(f"== {c.id} {c['title']}", flush=True)
        try:
            c.reset(); c.run("setup")
            if all(ok for ok, _ in c.check()):
                bad.append((c.id, "el check PASA antes de resolver")); continue
            c.run("solution")
            ok, r = passes(c)
            if not ok:
                bad.append((c.id, f"el check FALLA tras la solución: {r}"))
        except Exception as e:
            bad.append((c.id, repr(e)))
        finally:
            c.reset()
    for i, m in bad:
        print(f"✘ {i}: {m}")
    print("OK" if not bad else f"{len(bad)} retos fallan")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(set(sys.argv[1:]))
