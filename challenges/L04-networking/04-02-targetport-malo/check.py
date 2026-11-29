from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    rc, out = k.exec("c0402", "client", "wget -qO- -T3 http://web")
    t(rc == 0 and "nginx" in out.lower(), tr("Desde `client`, `http://web` devuelve la página de nginx", "From `client`, `http://web` returns the nginx page"))
    d = k.get("c0402", "deploy", "web")
    t(d["spec"]["template"]["spec"]["containers"][0]["image"] == "nginx:1.27-alpine", tr("El deployment no se ha tocado", "The deployment has not been touched"))
    return r
