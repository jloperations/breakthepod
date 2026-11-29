from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    d = k.get("c0202", "deploy", "web")
    t(d, tr("Existe `web`", "`web` exists"))
    if not d: return r
    t(d["spec"]["template"]["spec"]["containers"][0]["image"] == "nginx:1.27-alpine", tr("Imagen restaurada a 1.27-alpine", "Image restored to 1.27-alpine"))
    t(d["status"].get("availableReplicas") == 2 and d["status"].get("replicas") == 2, tr(f"2 réplicas disponibles y sin pods sobrantes (actual: {d['status'].get('availableReplicas')}/{d['status'].get('replicas')})", f"2 available replicas and no leftover pods (current: {d['status'].get('availableReplicas')}/{d['status'].get('replicas')})"))
    return r
