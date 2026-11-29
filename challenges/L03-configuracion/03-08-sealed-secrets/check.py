from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    ss = k.get("c0308", "sealedsecret", "api-key")
    t(ss, tr("Existe el SealedSecret `api-key`", "SealedSecret `api-key` exists"))
    s = k.get("c0308", "secret", "api-key")
    t(s, tr("El controlador generó el Secret `api-key`", "The controller generated Secret `api-key`"))
    if s:
        import base64
        t(base64.b64decode(s["data"].get("token", "")).decode() == "abc123", tr("El Secret contiene token=abc123", "The Secret contains token=abc123"))
        t(s["metadata"].get("ownerReferences", [{}])[0].get("kind") == "SealedSecret", tr("El Secret pertenece al SealedSecret (no se creó a mano)", "The Secret is owned by the SealedSecret (not created by hand)"))
    return r
