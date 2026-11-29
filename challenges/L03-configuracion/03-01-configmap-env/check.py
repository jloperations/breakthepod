from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    cm = k.get("c0301", "cm", "app-config")
    t(cm and cm["data"] == {"LOG_LEVEL": "debug", "REGION": "eu-west-1"}, tr("ConfigMap `app-config` con las dos claves", "ConfigMap `app-config` with both keys"))
    p = k.get("c0301", "pod", "app")
    t(p, tr("Existe el pod `app`", "Pod `app` exists"))
    if not p: return r
    ef = p["spec"]["containers"][0].get("envFrom", [])
    t(any(e.get("configMapRef", {}).get("name") == "app-config" for e in ef), tr("El pod usa `envFrom` con el ConfigMap", "The pod uses `envFrom` with the ConfigMap"))
    rc, out = k.exec("c0301", "app", "printenv LOG_LEVEL")
    t(out == "debug", tr(f"LOG_LEVEL=debug dentro del contenedor (actual: '{out}')", f"LOG_LEVEL=debug inside the container (current: '{out}')"))
    return r
