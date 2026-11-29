from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    np = k.get("c0406", "networkpolicy", "deny-egress")
    t(np, tr("La política `deny-egress` sigue existiendo", "Policy `deny-egress` still exists"))
    rc, out = k.exec("c0406", "app", "nslookup web.c0406.svc.cluster.local")
    t(rc == 0, tr("`app` resuelve nombres (DNS)", "`app` resolves names (DNS)"))
    rc, out = k.exec("c0406", "app", "wget -qO- -T3 http://web")
    t(rc == 0 and "nginx" in out.lower(), tr("`app` llega a `web:80`", "`app` reaches `web:80`"))
    return r
