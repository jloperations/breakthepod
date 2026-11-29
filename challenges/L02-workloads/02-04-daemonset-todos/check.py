from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    d = k.get("c0204", "ds", "agent")
    t(d, tr("Existe el DaemonSet `agent`", "DaemonSet `agent` exists"))
    if not d: return r
    n = len(k.get("", "nodes")["items"])
    s = d["status"]
    t(s.get("desiredNumberScheduled") == n, tr(f"Planificado en los {n} nodos (actual: {s.get('desiredNumberScheduled')})", f"Scheduled on all {n} nodes (current: {s.get('desiredNumberScheduled')})"))
    t(s.get("numberReady") == n, tr(f"{n} pods listos (actual: {s.get('numberReady')})", f"{n} pods ready (current: {s.get('numberReady')})"))
    return r
