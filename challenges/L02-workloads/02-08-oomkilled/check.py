from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    d = k.get("c0208", "deploy", "hungry")
    t(d, tr("Existe `hungry`", "`hungry` exists"))
    if not d: return r
    c = d["spec"]["template"]["spec"]["containers"][0]
    t("head -c 60000000" in " ".join(c["command"]), tr("El comando no se ha modificado", "The command has not been modified"))
    lim = c["resources"].get("limits", {}).get("memory", "0")
    mi = int(lim[:-2]) if lim.endswith("Mi") else (int(lim[:-2]) * 1024 if lim.endswith("Gi") else 0)
    t(mi >= 128, tr(f"Límite de memoria suficiente (actual: {lim})", f"Memory limit is sufficient (current: {lim})"))
    t(d["status"].get("availableReplicas") == 1, tr("1 réplica disponible", "1 replica available"))
    return r
