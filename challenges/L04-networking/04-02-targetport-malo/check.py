def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    rc, out = k.exec("c0402", "client", "wget -qO- -T3 http://web")
    t(rc == 0 and "nginx" in out.lower(), "Desde `client`, `http://web` devuelve la página de nginx")
    d = k.get("c0402", "deploy", "web")
    t(d["spec"]["template"]["spec"]["containers"][0]["image"] == "nginx:1.27-alpine", "El deployment no se ha tocado")
    return r
