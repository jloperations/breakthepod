from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0207", "pod", "app")
    t(p, tr("Existe el pod `app`", "Pod `app` exists"))
    if not p: return r
    t(p["spec"]["initContainers"][0]["name"] == "wait-cache", tr("El pod `app` no se ha modificado", "Pod `app` has not been modified"))
    t(p["status"].get("phase") == "Running", tr(f"app en Running (actual: {p['status'].get('phase')})", f"app Running (current: {p['status'].get('phase')})"))
    return r
