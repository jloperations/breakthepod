def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    import json
    rc, out = k.sh("kubectl config view -o json")
    cs = {c["name"]: c["context"] for c in json.loads(out).get("contexts", [])}
    c = cs.get("lab-dev")
    t(c, "Existe el contexto `lab-dev`")
    if not c: return r
    t(c["cluster"] == "kind-k8slab", f"Cluster kind-k8slab (actual: {c['cluster']})")
    t(c["user"] == "kind-k8slab", f"Usuario kind-k8slab (actual: {c['user']})")
    t(c.get("namespace") == "dev", f"Namespace por defecto dev (actual: {c.get('namespace')})")
    return r
