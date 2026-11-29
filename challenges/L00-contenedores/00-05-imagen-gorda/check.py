from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    i = k.docker("localhost:5001/lab/bloated:1")
    t(i, tr("Existe la imagen `localhost:5001/lab/bloated:1`", "Image `localhost:5001/lab/bloated:1` exists"))
    if not i: return r
    mb = i["Size"] / 1e6
    t(mb < 15, tr(f"Tamaño < 15 MB (actual: {mb:.1f} MB)", f"Size < 15 MB (current: {mb:.1f} MB)"))
    rc, out = k.sh("docker run --rm localhost:5001/lab/bloated:1")
    t(out.strip() == "hola", tr("El contenedor sigue imprimiendo `hola`", "The container still prints `hola`"))
    return r
