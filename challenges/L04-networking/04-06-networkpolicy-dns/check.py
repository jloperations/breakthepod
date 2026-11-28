def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    np = k.get("c0406", "networkpolicy", "deny-egress")
    t(np, "La política `deny-egress` sigue existiendo")
    rc, out = k.exec("c0406", "app", "nslookup web.c0406.svc.cluster.local")
    t(rc == 0, "`app` resuelve nombres (DNS)")
    rc, out = k.exec("c0406", "app", "wget -qO- -T3 http://web")
    t(rc == 0 and "nginx" in out.lower(), "`app` llega a `web:80`")
    return r
