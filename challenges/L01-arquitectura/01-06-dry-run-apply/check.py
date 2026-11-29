from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    import os
    p = os.path.expanduser(os.environ.get("K8SLAB_HOME", "~/.k8slab")) + "/work/01-06/web.yaml"
    t(os.path.exists(p), tr("Existe `web.yaml`", "`web.yaml` exists"))
    d = k.get("c0106", "deploy", "web")
    t(d, tr("Existe el deployment `web`", "Deployment `web` exists"))
    if not d: return r
    t(d["spec"]["replicas"] == 3, tr(f"3 réplicas (actual: {d['spec']['replicas']})", f"3 replicas (current: {d['spec']['replicas']})"))
    t(d["spec"]["template"]["spec"]["containers"][0]["image"] == "nginx:1.27-alpine", tr("Imagen nginx:1.27-alpine", "Image nginx:1.27-alpine"))
    t("kubectl.kubernetes.io/last-applied-configuration" in d["metadata"].get("annotations", {}), tr("Se creó con `kubectl apply`", "It was created with `kubectl apply`"))
    return r
