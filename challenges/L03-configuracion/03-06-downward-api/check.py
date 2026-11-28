def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0306", "pod", "whoami")
    t(p, "Existe `whoami`")
    if not p: return r
    env = {e["name"]: e.get("valueFrom", {}).get("fieldRef", {}).get("fieldPath") for e in p["spec"]["containers"][0].get("env", [])}
    t(env.get("POD_NAME") == "metadata.name", f"POD_NAME vía fieldRef metadata.name (actual: {env.get('POD_NAME')})")
    t(env.get("NODE_NAME") == "spec.nodeName", f"NODE_NAME vía fieldRef spec.nodeName (actual: {env.get('NODE_NAME')})")
    rc, out = k.exec("c0306", "whoami", "printenv NODE_NAME")
    t(out == p["spec"].get("nodeName"), "NODE_NAME coincide con el nodo real")
    return r
