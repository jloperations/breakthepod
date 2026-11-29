from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0003", "pod", "pinned")
    t(p, tr("Existe el pod `pinned`", "Pod `pinned` exists"))
    if not p: return r
    img = p["spec"]["containers"][0]["image"]
    rc, d = k.sh("cat ${K8SLAB_HOME:-$HOME/.k8slab}/work/00-03/digest")
    t("@sha256:" in img, tr(f"La imagen se referencia por digest (actual: {img})", f"The image is referenced by digest (current: {img})"))
    t(d and img.endswith(d), tr("El digest coincide con el publicado en el registry", "The digest matches the one published in the registry"))
    t(p["status"].get("phase") == "Running", tr(f"Pod Running (actual: {p['status'].get('phase')})", f"Pod Running (current: {p['status'].get('phase')})"))
    return r
