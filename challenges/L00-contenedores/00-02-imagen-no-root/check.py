def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    i = k.docker("localhost:5001/lab/hello:1")
    t(i, "La imagen `localhost:5001/lab/hello:1` existe localmente")
    if not i: return r
    u = i["Config"]["User"]
    t(u not in ("", "0", "root"), f"La imagen define un usuario no-root (actual: '{u}')")
    rc, out = k.sh("curl -s localhost:5001/v2/lab/hello/tags/list")
    t('"1"' in out, "La imagen está publicada en el registry local")
    return r
