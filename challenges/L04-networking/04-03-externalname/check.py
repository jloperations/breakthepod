def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    s = k.get("c0403", "svc", "legacy")
    t(s, "Existe el Service `legacy`")
    if not s: return r
    t(s["spec"]["type"] == "ExternalName", f"Tipo ExternalName (actual: {s['spec']['type']})")
    t(s["spec"].get("externalName") == "legacy.example.internal", f"externalName correcto (actual: {s['spec'].get('externalName')})")
    return r
