def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    d = k.get("c0201", "deploy", "web")
    t(d, "Existe `web`")
    if not d: return r
    ru = d["spec"]["strategy"].get("rollingUpdate", {})
    t(str(ru.get("maxUnavailable")) == "0", f"maxUnavailable=0 (actual: {ru.get('maxUnavailable')})")
    t(str(ru.get("maxSurge")) == "1", f"maxSurge=1 (actual: {ru.get('maxSurge')})")
    t(d["spec"]["template"]["spec"]["containers"][0]["image"] == "nginx:1.27-alpine", "Imagen 1.27-alpine")
    s = d["status"]
    t(s.get("updatedReplicas") == 3 and s.get("availableReplicas") == 3, f"3 réplicas actualizadas y disponibles ({s.get('updatedReplicas')}/{s.get('availableReplicas')})")
    return r
