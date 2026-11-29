from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    h = k.get("c0407", "httproute", "split")
    t(h, tr("Existe el HTTPRoute `split`", "HTTPRoute `split` exists"))
    if not h: return r
    refs = {b["name"]: b.get("weight", 1) for rule in h["spec"]["rules"] for b in rule.get("backendRefs", [])}
    t(refs.get("web-v1") == 80 and refs.get("web-v2") == 20, tr(f"Pesos 80/20 (actual: {refs})", f"Weights 80/20 (current: {refs})"))
    t(any(p["name"] == "gw" for p in h["spec"].get("parentRefs", [])), tr("Asociado al Gateway `gw`", "Attached to Gateway `gw`"))
    acc = [c for p in h.get("status", {}).get("parents", []) for c in p["conditions"] if c["type"] == "Accepted"]
    t(acc and acc[0]["status"] == "True", tr("El Gateway ha aceptado la ruta", "The Gateway has accepted the route"))
    return r
