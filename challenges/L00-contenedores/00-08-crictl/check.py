from btp.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    rc, out = k.sh("docker exec btp-worker crictl images")
    t("lab/crictl-demo" in out, tr("`btp-worker` tiene la imagen `lab/crictl-demo`", "`btp-worker` has the `lab/crictl-demo` image"))
    return r
