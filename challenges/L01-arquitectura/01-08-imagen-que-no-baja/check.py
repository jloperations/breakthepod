from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0108", "pod", "frontend")
    t(p, tr("Existe el pod `frontend`", "Pod `frontend` exists"))
    if not p: return r
    img = p["spec"]["containers"][0]["image"]
    t(img == "nginx:1.27-alpine", tr(f"Imagen nginx:1.27-alpine (actual: {img})", f"Image nginx:1.27-alpine (current: {img})"))
    t(p["status"].get("phase") == "Running", tr(f"Fase Running (actual: {p['status'].get('phase')})", f"Phase Running (current: {p['status'].get('phase')})"))
    return r
