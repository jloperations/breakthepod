def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    j = k.get("c0205", "job", "batch")
    t(j, "Existe el Job `batch`")
    if not j: return r
    sp = j["spec"]
    t(sp.get("completions") == 6, f"completions=6 (actual: {sp.get('completions')})")
    t(sp.get("parallelism") == 2, f"parallelism=2 (actual: {sp.get('parallelism')})")
    t(sp.get("backoffLimit") == 1, f"backoffLimit=1 (actual: {sp.get('backoffLimit')})")
    t(j["status"].get("succeeded") == 6, f"6 tareas completadas (actual: {j['status'].get('succeeded', 0)}); espera unos segundos")
    return r
