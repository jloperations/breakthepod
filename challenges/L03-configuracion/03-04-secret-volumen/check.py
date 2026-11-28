def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    p = k.get("c0304", "pod", "signer")
    t(p, "Existe el pod `signer`")
    if not p: return r
    vols = [v for v in p["spec"]["volumes"] if "secret" in v]
    t(vols and vols[0]["secret"]["secretName"] == "tls-key", "Monta el Secret `tls-key`")
    t(vols and vols[0]["secret"].get("defaultMode") == 256, f"defaultMode 0400 (actual: {vols[0]['secret'].get('defaultMode') if vols else None})")
    t(any(m["mountPath"] == "/etc/keys" for m in p["spec"]["containers"][0]["volumeMounts"]), "Montado en /etc/keys")
    rc, out = k.exec("c0304", "signer", "stat -L -c %a /etc/keys/key.pem")
    t(out == "400", f"Permisos reales 400 (actual: {out})")
    return r
