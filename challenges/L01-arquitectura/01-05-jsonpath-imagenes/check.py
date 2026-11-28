def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    import os
    p = os.path.expanduser(os.environ.get("K8SLAB_HOME", "~/.k8slab")) + "/work/01-05/images.txt"
    t(os.path.exists(p), "Existe `images.txt`")
    if not os.path.exists(p): return r
    pods = k.get("c0105", "pods")["items"]
    want = sorted({c["image"] for x in pods for c in x["spec"]["containers"]})
    got = open(p).read().split()
    t(got == want, f"Contenido correcto (esperado {want}, actual {got})")
    return r
