from k8slab.engine import tr


def check(k):
    res = []
    ns = [n.metadata.name for n in k.core.list_namespace().items]
    res.append(("shop" in ns, tr("El namespace `shop` existe", "Namespace `shop` exists")))
    p = k.pod("shop", "web") if "shop" in ns else None
    res.append((p is not None, tr("El pod `web` existe en `shop`", "Pod `web` exists in `shop`")))
    if p:
        l = p.metadata.labels or {}
        res.append((l.get("app") == "web" and l.get("tier") == "frontend", tr(f"Etiquetas app=web, tier=frontend (actuales: {l})", f"Labels app=web, tier=frontend (current: {l})")))
        res.append((p.spec.containers[0].image == "nginx:1.27-alpine", tr(f"Imagen nginx:1.27-alpine (actual: {p.spec.containers[0].image})", f"Image nginx:1.27-alpine (current: {p.spec.containers[0].image})")))
        res.append((p.status.phase == "Running", tr(f"Pod en Running (actual: {p.status.phase})", f"Pod Running (current: {p.status.phase})")))
    return res
