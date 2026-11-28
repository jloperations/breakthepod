def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0307", "pod", "bundle")
    t(p, "Existe `bundle`")
    if not p: return r
    pv = [v["projected"]["sources"] for v in p["spec"]["volumes"] if "projected" in v]
    t(pv, "Usa un volumen `projected`")
    kinds = {next(iter(s)) for s in pv[0]} if pv else set()
    t({"configMap", "secret"} <= kinds, f"Incluye configMap y secret (actual: {kinds})")
    rc, out = k.exec("c0307", "bundle", "ls /etc/all")
    t(out.split() == ["a", "b"], f"/etc/all contiene a y b (actual: {out.split()})")
    return r
