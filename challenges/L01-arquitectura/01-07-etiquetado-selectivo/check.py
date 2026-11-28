def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    pods = k.get("c0107", "pods")["items"]
    t(len(pods) == 4, "Siguen existiendo los 4 pods")
    for p in pods:
        l = p["metadata"].get("labels", {})
        if l.get("app") == "api":
            t(l.get("env") == "prod", f"{p['metadata']['name']} lleva env=prod")
        else:
            t("env" not in l, f"{p['metadata']['name']} NO lleva env")
    return r
