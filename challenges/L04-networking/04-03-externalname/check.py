from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    s = k.get("c0403", "svc", "legacy")
    t(s, tr("Existe el Service `legacy`", "Service `legacy` exists"))
    if not s: return r
    t(s["spec"]["type"] == "ExternalName", tr(f"Tipo ExternalName (actual: {s['spec']['type']})", f"Type ExternalName (current: {s['spec']['type']})"))
    t(s["spec"].get("externalName") == "legacy.example.internal", tr(f"externalName correcto (actual: {s['spec'].get('externalName')})", f"Correct externalName (current: {s['spec'].get('externalName')})"))
    return r
