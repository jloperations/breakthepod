from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    ok = k.exec("c0405", "client-ok", "wget -qO- -T3 http://web")
    bad = k.exec("c0405", "client-bad", "wget -qO- -T3 http://web")
    t(ok[0] == 0, tr("`client-ok` llega a `web`", "`client-ok` reaches `web`"))
    t(bad[0] != 0, tr("`client-bad` está bloqueado", "`client-bad` is blocked"))
    nps = k.get("c0405", "networkpolicy")["items"]
    t(len(nps) >= 1, tr("Hay NetworkPolicies en el namespace", "There are NetworkPolicies in the namespace"))
    return r
