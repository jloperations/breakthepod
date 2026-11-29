from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0304", "pod", "signer")
    t(p, tr("Existe el pod `signer`", "Pod `signer` exists"))
    if not p: return r
    vols = [v for v in p["spec"]["volumes"] if "secret" in v]
    t(vols and vols[0]["secret"]["secretName"] == "tls-key", tr("Monta el Secret `tls-key`", "Mounts Secret `tls-key`"))
    t(vols and vols[0]["secret"].get("defaultMode") == 256, tr(f"defaultMode 0400 (actual: {vols[0]['secret'].get('defaultMode') if vols else None})", f"defaultMode 0400 (current: {vols[0]['secret'].get('defaultMode') if vols else None})"))
    t(any(m["mountPath"] == "/etc/keys" for m in p["spec"]["containers"][0]["volumeMounts"]), tr("Montado en /etc/keys", "Mounted at /etc/keys"))
    rc, out = k.exec("c0304", "signer", "stat -L -c %a /etc/keys/key.pem")
    t(out == "400", tr(f"Permisos reales 400 (actual: {out})", f"Actual permissions 400 (current: {out})"))
    return r
