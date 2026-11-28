def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    d = k.get("c0204", "ds", "agent")
    t(d, "Existe el DaemonSet `agent`")
    if not d: return r
    n = len(k.get("", "nodes")["items"])
    s = d["status"]
    t(s.get("desiredNumberScheduled") == n, f"Planificado en los {n} nodos (actual: {s.get('desiredNumberScheduled')})")
    t(s.get("numberReady") == n, f"{n} pods listos (actual: {s.get('numberReady')})")
    return r
