def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    i = k.docker("lab00-limits")
    t(i, "Existe el contenedor `lab00-limits`")
    if not i: return r
    hc = i["HostConfig"]
    t(i["State"]["Running"], "Está en ejecución")
    t(hc["Memory"] == 64 * 1024 * 1024, f"Límite de memoria 64 MiB (actual: {hc['Memory']})")
    t(hc["NanoCpus"] == 500_000_000, f"Límite de CPU 0.5 (actual: {hc['NanoCpus'] / 1e9})")
    return r
