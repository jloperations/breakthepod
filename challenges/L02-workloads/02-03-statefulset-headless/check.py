from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    s = k.get("c0203", "sts", "db")
    t(s, tr("Existe el StatefulSet `db`", "StatefulSet `db` exists"))
    svc = k.get("c0203", "svc", "db")
    t(svc, tr("Existe el Service `db`", "Service `db` exists"))
    if not (s and svc): return r
    t(svc["spec"].get("clusterIP") == "None", tr(f"Service headless (clusterIP: {svc['spec'].get('clusterIP')})", f"Headless Service (clusterIP: {svc['spec'].get('clusterIP')})"))
    t(s["spec"]["serviceName"] == "db", "serviceName=db")
    t(s["spec"]["replicas"] == 3 and s["status"].get("readyReplicas") == 3, tr(f"3 réplicas listas ({s['status'].get('readyReplicas')})", f"3 replicas ready ({s['status'].get('readyReplicas')})"))
    return r
