def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0302", "pod", "web")
    t(p, "Existe `web`")
    if not p: return r
    t(p["spec"]["containers"][0]["env"][0]["valueFrom"]["configMapKeyRef"]["name"] == "settings", "El pod no se ha modificado")
    cm = k.get("c0302", "cm", "settings")
    t(cm and "mode" in cm.get("data", {}), "Existe el ConfigMap `settings` con la clave `mode`")
    t(p["status"].get("phase") == "Running", f"Running (actual: {p['status'].get('phase')})")
    return r
