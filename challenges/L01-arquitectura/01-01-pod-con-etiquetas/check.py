def check(k):
    res = []
    ns = [n.metadata.name for n in k.core.list_namespace().items]
    res.append(("shop" in ns, "El namespace `shop` existe"))
    p = k.pod("shop", "web") if "shop" in ns else None
    res.append((p is not None, "El pod `web` existe en `shop`"))
    if p:
        l = p.metadata.labels or {}
        res.append((l.get("app") == "web" and l.get("tier") == "frontend", f"Etiquetas app=web, tier=frontend (actuales: {l})"))
        res.append((p.spec.containers[0].image == "nginx:1.27-alpine", f"Imagen nginx:1.27-alpine (actual: {p.spec.containers[0].image})"))
        res.append((p.status.phase == "Running", f"Pod en Running (actual: {p.status.phase})"))
    return res
