from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    pods = k.get("c0107", "pods")["items"]
    t(len(pods) == 4, tr("Siguen existiendo los 4 pods", "All 4 pods still exist"))
    for p in pods:
        l = p["metadata"].get("labels", {})
        if l.get("app") == "api":
            t(l.get("env") == "prod", tr(f"{p['metadata']['name']} lleva env=prod", f"{p['metadata']['name']} has env=prod"))
        else:
            t("env" not in l, tr(f"{p['metadata']['name']} NO lleva env", f"{p['metadata']['name']} does NOT have env"))
    return r
