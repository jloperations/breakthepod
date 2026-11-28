def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    s = k.get("c0303", "secret", "db-cred")
    t(s, "Existe el Secret `db-cred`")
    p = k.get("c0303", "pod", "client")
    t(p, "Existe el pod `client`")
    if not (s and p): return r
    env = {e["name"]: e for e in p["spec"]["containers"][0].get("env", [])}
    t("secretKeyRef" in env.get("DB_USER", {}).get("valueFrom", {}) and "secretKeyRef" in env.get("DB_PASSWORD", {}).get("valueFrom", {}), "Variables vía `secretKeyRef`")
    rc, out = k.exec("c0303", "client", "printenv DB_PASSWORD")
    t(out == "Sup3rS3cret", "DB_PASSWORD correcto dentro del contenedor")
    rc, out = k.exec("c0303", "client", "printenv DB_USER")
    t(out == "admin", "DB_USER correcto")
    return r
