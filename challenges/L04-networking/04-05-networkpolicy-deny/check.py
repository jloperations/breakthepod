def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    ok = k.exec("c0405", "client-ok", "wget -qO- -T3 http://web")
    bad = k.exec("c0405", "client-bad", "wget -qO- -T3 http://web")
    t(ok[0] == 0, "`client-ok` llega a `web`")
    t(bad[0] != 0, "`client-bad` está bloqueado")
    nps = k.get("c0405", "networkpolicy")["items"]
    t(len(nps) >= 1, "Hay NetworkPolicies en el namespace")
    return r
