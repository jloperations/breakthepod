from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0306", "pod", "whoami")
    t(p, tr("Existe `whoami`", "`whoami` exists"))
    if not p: return r
    env = {e["name"]: e.get("valueFrom", {}).get("fieldRef", {}).get("fieldPath") for e in p["spec"]["containers"][0].get("env", [])}
    t(env.get("POD_NAME") == "metadata.name", tr(f"POD_NAME vía fieldRef metadata.name (actual: {env.get('POD_NAME')})", f"POD_NAME via fieldRef metadata.name (current: {env.get('POD_NAME')})"))
    t(env.get("NODE_NAME") == "spec.nodeName", tr(f"NODE_NAME vía fieldRef spec.nodeName (actual: {env.get('NODE_NAME')})", f"NODE_NAME via fieldRef spec.nodeName (current: {env.get('NODE_NAME')})"))
    rc, out = k.exec("c0306", "whoami", "printenv NODE_NAME")
    t(out == p["spec"].get("nodeName"), tr("NODE_NAME coincide con el nodo real", "NODE_NAME matches the real node"))
    return r
