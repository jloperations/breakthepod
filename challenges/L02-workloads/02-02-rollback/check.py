def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    d = k.get("c0202", "deploy", "web")
    t(d, "Existe `web`")
    if not d: return r
    t(d["spec"]["template"]["spec"]["containers"][0]["image"] == "nginx:1.27-alpine", "Imagen restaurada a 1.27-alpine")
    t(d["status"].get("availableReplicas") == 2 and d["status"].get("replicas") == 2, f"2 réplicas disponibles y sin pods sobrantes (actual: {d['status'].get('availableReplicas')}/{d['status'].get('replicas')})")
    return r
