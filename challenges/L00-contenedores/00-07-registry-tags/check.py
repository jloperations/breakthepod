from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    import urllib.request
    def dg(tag):
        rq = urllib.request.Request(f"http://localhost:5001/v2/lab/tools/manifests/{tag}", method="HEAD", headers={"Accept": "application/vnd.oci.image.index.v1+json, application/vnd.docker.distribution.manifest.v2+json, application/vnd.oci.image.manifest.v1+json, application/vnd.docker.distribution.manifest.list.v2+json"})
        try:
            return urllib.request.urlopen(rq, timeout=5).headers.get("Docker-Content-Digest")
        except Exception:
            return None
    a, b = dg("v1"), dg("stable")
    t(a, tr("Existe `lab/tools:v1`", "`lab/tools:v1` exists"))
    t(b, tr("Existe `lab/tools:stable`", "`lab/tools:stable` exists"))
    t(a and a == b, tr("Ambos tags tienen el mismo digest", "Both tags have the same digest"))
    return r
