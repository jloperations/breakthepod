def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    cm = k.get("c0305", "cm", "flags")
    t(cm, "Existe `flags`")
    if not cm: return r
    t(cm.get("data") == {"NEW_UI": "true"}, "Datos NEW_UI=true")
    t(cm.get("immutable") is True, "immutable: true")
    return r
