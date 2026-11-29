from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    w, p = k.docker("lab00-web"), k.docker("lab00-probe")
    t(p and p["State"]["Running"], tr("`lab00-probe` está en ejecución", "`lab00-probe` is running"))
    if not (w and p): return r
    t(p["HostConfig"]["NetworkMode"] == "container:" + w["Id"], tr(f"Comparte la red de lab00-web (actual: {p['HostConfig']['NetworkMode'][:30]})", f"Shares the lab00-web network (current: {p['HostConfig']['NetworkMode'][:30]})"))
    rc, out = k.sh("docker exec lab00-probe wget -qO- localhost")
    t("nginx" in out.lower(), tr("wget a localhost desde la sonda llega a nginx", "wget to localhost from the probe reaches nginx"))
    return r
