def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    i = k.docker("localhost:5001/lab/bloated:1")
    t(i, "Existe la imagen `localhost:5001/lab/bloated:1`")
    if not i: return r
    mb = i["Size"] / 1e6
    t(mb < 15, f"Tamaño < 15 MB (actual: {mb:.1f} MB)")
    rc, out = k.sh("docker run --rm localhost:5001/lab/bloated:1")
    t(out.strip() == "hola", "El contenedor sigue imprimiendo `hola`")
    return r
