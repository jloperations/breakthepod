def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    s = k.get("c0203", "sts", "db")
    t(s, "Existe el StatefulSet `db`")
    svc = k.get("c0203", "svc", "db")
    t(svc, "Existe el Service `db`")
    if not (s and svc): return r
    t(svc["spec"].get("clusterIP") == "None", f"Service headless (clusterIP: {svc['spec'].get('clusterIP')})")
    t(s["spec"]["serviceName"] == "db", "serviceName=db")
    t(s["spec"]["replicas"] == 3 and s["status"].get("readyReplicas") == 3, f"3 réplicas listas ({s['status'].get('readyReplicas')})")
    return r
