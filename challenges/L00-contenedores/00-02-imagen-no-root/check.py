from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    i = k.docker("localhost:5001/lab/hello:1")
    t(i, tr("La imagen `localhost:5001/lab/hello:1` existe localmente", "Image `localhost:5001/lab/hello:1` exists locally"))
    if not i: return r
    u = i["Config"]["User"]
    t(u not in ("", "0", "root"), tr(f"La imagen define un usuario no-root (actual: '{u}')", f"The image defines a non-root user (current: '{u}')"))
    rc, out = k.sh("curl -s localhost:5001/v2/lab/hello/tags/list")
    t('"1"' in out, tr("La imagen está publicada en el registry local", "The image is published in the local registry"))
    return r
