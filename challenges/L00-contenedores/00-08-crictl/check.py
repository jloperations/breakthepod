from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    rc, out = k.sh("docker exec k8slab-worker crictl images")
    t("lab/crictl-demo" in out, tr("`k8slab-worker` tiene la imagen `lab/crictl-demo`", "`k8slab-worker` has the `lab/crictl-demo` image"))
    return r
