from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    d = k.get("c0201", "deploy", "web")
    t(d, tr("Existe `web`", "`web` exists"))
    if not d: return r
    ru = d["spec"]["strategy"].get("rollingUpdate", {})
    t(str(ru.get("maxUnavailable")) == "0", tr(f"maxUnavailable=0 (actual: {ru.get('maxUnavailable')})", f"maxUnavailable=0 (current: {ru.get('maxUnavailable')})"))
    t(str(ru.get("maxSurge")) == "1", tr(f"maxSurge=1 (actual: {ru.get('maxSurge')})", f"maxSurge=1 (current: {ru.get('maxSurge')})"))
    t(d["spec"]["template"]["spec"]["containers"][0]["image"] == "nginx:1.27-alpine", tr("Imagen 1.27-alpine", "Image 1.27-alpine"))
    s = d["status"]
    t(s.get("updatedReplicas") == 3 and s.get("availableReplicas") == 3, tr(f"3 réplicas actualizadas y disponibles ({s.get('updatedReplicas')}/{s.get('availableReplicas')})", f"3 replicas updated and available ({s.get('updatedReplicas')}/{s.get('availableReplicas')})"))
    return r
