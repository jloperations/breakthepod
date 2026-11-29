from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    i = k.docker("lab00-limits")
    t(i, tr("Existe el contenedor `lab00-limits`", "Container `lab00-limits` exists"))
    if not i: return r
    hc = i["HostConfig"]
    t(i["State"]["Running"], tr("Está en ejecución", "It is running"))
    t(hc["Memory"] == 64 * 1024 * 1024, tr(f"Límite de memoria 64 MiB (actual: {hc['Memory']})", f"Memory limit 64 MiB (current: {hc['Memory']})"))
    t(hc["NanoCpus"] == 500_000_000, tr(f"Límite de CPU 0.5 (actual: {hc['NanoCpus'] / 1e9})", f"CPU limit 0.5 (current: {hc['NanoCpus'] / 1e9})"))
    return r
