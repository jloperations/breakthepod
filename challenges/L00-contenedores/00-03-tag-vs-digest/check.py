def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0003", "pod", "pinned")
    t(p, "Existe el pod `pinned`")
    if not p: return r
    img = p["spec"]["containers"][0]["image"]
    rc, d = k.sh("cat ${K8SLAB_HOME:-$HOME/.k8slab}/work/00-03/digest")
    t("@sha256:" in img, f"La imagen se referencia por digest (actual: {img})")
    t(d and img.endswith(d), "El digest coincide con el publicado en el registry")
    t(p["status"].get("phase") == "Running", f"Pod Running (actual: {p['status'].get('phase')})")
    return r
