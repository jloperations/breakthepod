def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    s = k.get("c0401", "svc", "web")
    t(s, "Existe el Service `web`")
    if not s: return r
    t(s["spec"]["type"] == "NodePort", f"Tipo NodePort (actual: {s['spec']['type']})")
    t(s["spec"]["ports"][0].get("nodePort") == 30080, f"nodePort 30080 (actual: {s['spec']['ports'][0].get('nodePort')})")
    es = k.get("c0401", "endpointslices", "-l kubernetes.io/service-name=web")
    t(es and sum(1 for s in es["items"] for e in s.get("endpoints", []) if e["conditions"].get("ready")) >= 2, "El Service tiene 2 endpoints listos")
    return r
