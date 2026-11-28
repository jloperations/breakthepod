def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    i = k.docker("localhost:5001/lab/gohello:1")
    t(i, "Existe la imagen")
    if not i: return r
    mb = i["Size"] / 1e6
    t(mb < 30, f"Tamaño < 30 MB (actual: {mb:.1f} MB)")
    rc, out = k.sh("docker run --rm localhost:5001/lab/gohello:1")
    t(out.strip() == "hola desde go", f"Imprime `hola desde go` (actual: {out[:40]})")
    return r
