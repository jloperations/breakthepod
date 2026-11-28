def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    import os
    p = os.path.expanduser(os.environ.get("K8SLAB_HOME", "~/.k8slab")) + "/work/01-06/web.yaml"
    t(os.path.exists(p), "Existe `web.yaml`")
    d = k.get("c0106", "deploy", "web")
    t(d, "Existe el deployment `web`")
    if not d: return r
    t(d["spec"]["replicas"] == 3, f"3 réplicas (actual: {d['spec']['replicas']})")
    t(d["spec"]["template"]["spec"]["containers"][0]["image"] == "nginx:1.27-alpine", "Imagen nginx:1.27-alpine")
    t("kubectl.kubernetes.io/last-applied-configuration" in d["metadata"].get("annotations", {}), "Se creó con `kubectl apply`")
    return r
