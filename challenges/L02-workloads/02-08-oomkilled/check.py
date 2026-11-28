def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    d = k.get("c0208", "deploy", "hungry")
    t(d, "Existe `hungry`")
    if not d: return r
    c = d["spec"]["template"]["spec"]["containers"][0]
    t("head -c 60000000" in " ".join(c["command"]), "El comando no se ha modificado")
    lim = c["resources"].get("limits", {}).get("memory", "0")
    mi = int(lim[:-2]) if lim.endswith("Mi") else (int(lim[:-2]) * 1024 if lim.endswith("Gi") else 0)
    t(mi >= 128, f"Límite de memoria suficiente (actual: {lim})")
    t(d["status"].get("availableReplicas") == 1, "1 réplica disponible")
    return r
