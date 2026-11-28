def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    rc, out = k.sh("docker exec k8slab-worker crictl images")
    t("lab/crictl-demo" in out, "`k8slab-worker` tiene la imagen `lab/crictl-demo`")
    return r
