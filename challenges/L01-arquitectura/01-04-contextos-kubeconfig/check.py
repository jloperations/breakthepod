from btp.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    import json
    rc, out = k.sh("kubectl config view -o json")
    cs = {c["name"]: c["context"] for c in json.loads(out).get("contexts", [])}
    c = cs.get("lab-dev")
    t(c, tr("Existe el contexto `lab-dev`", "Context `lab-dev` exists"))
    if not c: return r
    t(c["cluster"] == "kind-btp", tr(f"Cluster kind-btp (actual: {c['cluster']})", f"Cluster kind-btp (current: {c['cluster']})"))
    t(c["user"] == "kind-btp", tr(f"Usuario kind-btp (actual: {c['user']})", f"User kind-btp (current: {c['user']})"))
    t(c.get("namespace") == "dev", tr(f"Namespace por defecto dev (actual: {c.get('namespace')})", f"Default namespace dev (current: {c.get('namespace')})"))
    return r
