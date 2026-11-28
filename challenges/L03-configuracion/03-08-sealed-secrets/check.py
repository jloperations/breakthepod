def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    ss = k.get("c0308", "sealedsecret", "api-key")
    t(ss, "Existe el SealedSecret `api-key`")
    s = k.get("c0308", "secret", "api-key")
    t(s, "El controlador generó el Secret `api-key`")
    if s:
        import base64
        t(base64.b64decode(s["data"].get("token", "")).decode() == "abc123", "El Secret contiene token=abc123")
        t(s["metadata"].get("ownerReferences", [{}])[0].get("kind") == "SealedSecret", "El Secret pertenece al SealedSecret (no se creó a mano)")
    return r
