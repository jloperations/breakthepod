from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0302", "pod", "web")
    t(p, tr("Existe `web`", "`web` exists"))
    if not p: return r
    t(p["spec"]["containers"][0]["env"][0]["valueFrom"]["configMapKeyRef"]["name"] == "settings", tr("El pod no se ha modificado", "The pod has not been modified"))
    cm = k.get("c0302", "cm", "settings")
    t(cm and "mode" in cm.get("data", {}), tr("Existe el ConfigMap `settings` con la clave `mode`", "ConfigMap `settings` exists with key `mode`"))
    t(p["status"].get("phase") == "Running", tr(f"Running (actual: {p['status'].get('phase')})", f"Running (current: {p['status'].get('phase')})"))
    return r
