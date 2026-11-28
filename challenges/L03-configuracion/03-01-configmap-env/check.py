def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    cm = k.get("c0301", "cm", "app-config")
    t(cm and cm["data"] == {"LOG_LEVEL": "debug", "REGION": "eu-west-1"}, "ConfigMap `app-config` con las dos claves")
    p = k.get("c0301", "pod", "app")
    t(p, "Existe el pod `app`")
    if not p: return r
    ef = p["spec"]["containers"][0].get("envFrom", [])
    t(any(e.get("configMapRef", {}).get("name") == "app-config" for e in ef), "El pod usa `envFrom` con el ConfigMap")
    rc, out = k.exec("c0301", "app", "printenv LOG_LEVEL")
    t(out == "debug", f"LOG_LEVEL=debug dentro del contenedor (actual: '{out}')")
    return r
