def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0108", "pod", "frontend")
    t(p, "Existe el pod `frontend`")
    if not p: return r
    img = p["spec"]["containers"][0]["image"]
    t(img == "nginx:1.27-alpine", f"Imagen nginx:1.27-alpine (actual: {img})")
    t(p["status"].get("phase") == "Running", f"Fase Running (actual: {p['status'].get('phase')})")
    return r
