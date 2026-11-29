from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    i = k.docker("localhost:5001/lab/gohello:1")
    t(i, tr("Existe la imagen", "The image exists"))
    if not i: return r
    mb = i["Size"] / 1e6
    t(mb < 30, tr(f"Tamaño < 30 MB (actual: {mb:.1f} MB)", f"Size < 30 MB (current: {mb:.1f} MB)"))
    rc, out = k.sh("docker run --rm localhost:5001/lab/gohello:1")
    t(out.strip() == "hola desde go", tr(f"Imprime `hola desde go` (actual: {out[:40]})", f"Prints `hola desde go` (current: {out[:40]})"))
    return r
