from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0307", "pod", "bundle")
    t(p, tr("Existe `bundle`", "`bundle` exists"))
    if not p: return r
    pv = [v["projected"]["sources"] for v in p["spec"]["volumes"] if "projected" in v]
    t(pv, tr("Usa un volumen `projected`", "Uses a `projected` volume"))
    kinds = {next(iter(s)) for s in pv[0]} if pv else set()
    t({"configMap", "secret"} <= kinds, tr(f"Incluye configMap y secret (actual: {kinds})", f"Includes configMap and secret (current: {kinds})"))
    rc, out = k.exec("c0307", "bundle", "ls /etc/all")
    t(out.split() == ["a", "b"], tr(f"/etc/all contiene a y b (actual: {out.split()})", f"/etc/all contains a and b (current: {out.split()})"))
    return r
