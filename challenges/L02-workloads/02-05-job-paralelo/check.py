from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    j = k.get("c0205", "job", "batch")
    t(j, tr("Existe el Job `batch`", "Job `batch` exists"))
    if not j: return r
    sp = j["spec"]
    t(sp.get("completions") == 6, tr(f"completions=6 (actual: {sp.get('completions')})", f"completions=6 (current: {sp.get('completions')})"))
    t(sp.get("parallelism") == 2, tr(f"parallelism=2 (actual: {sp.get('parallelism')})", f"parallelism=2 (current: {sp.get('parallelism')})"))
    t(sp.get("backoffLimit") == 1, tr(f"backoffLimit=1 (actual: {sp.get('backoffLimit')})", f"backoffLimit=1 (current: {sp.get('backoffLimit')})"))
    t(j["status"].get("succeeded") == 6, tr(f"6 tareas completadas (actual: {j['status'].get('succeeded', 0)}); espera unos segundos", f"6 tasks completed (current: {j['status'].get('succeeded', 0)}); wait a few seconds"))
    return r
