from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    import json
    rc, out = k.sh("kubectl config view -o json")
    cs = {c["name"]: c["context"] for c in json.loads(out).get("contexts", [])}
    c = cs.get("lab-dev")
    t(c, tr("Existe el contexto `lab-dev`", "Context `lab-dev` exists"))
    if not c: return r
    t(c["cluster"] == "kind-k8slab", tr(f"Cluster kind-k8slab (actual: {c['cluster']})", f"Cluster kind-k8slab (current: {c['cluster']})"))
    t(c["user"] == "kind-k8slab", tr(f"Usuario kind-k8slab (actual: {c['user']})", f"User kind-k8slab (current: {c['user']})"))
    t(c.get("namespace") == "dev", tr(f"Namespace por defecto dev (actual: {c.get('namespace')})", f"Default namespace dev (current: {c.get('namespace')})"))
    return r
