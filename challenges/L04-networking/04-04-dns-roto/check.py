def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0404", "pod", "dns-victim")
    t(p, "Existe `dns-victim`")
    if not p: return r
    rc, out = k.exec("c0404", "dns-victim", "nslookup kubernetes.default.svc.cluster.local")
    t(rc == 0, "`nslookup kubernetes.default.svc.cluster.local` funciona desde el pod")
    return r
