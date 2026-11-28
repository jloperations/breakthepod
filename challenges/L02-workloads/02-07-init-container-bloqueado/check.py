def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0207", "pod", "app")
    t(p, "Existe el pod `app`")
    if not p: return r
    t(p["spec"]["initContainers"][0]["name"] == "wait-cache", "El pod `app` no se ha modificado")
    t(p["status"].get("phase") == "Running", f"app en Running (actual: {p['status'].get('phase')})")
    return r
