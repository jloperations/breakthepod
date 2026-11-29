from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    s = k.get("c0303", "secret", "db-cred")
    t(s, tr("Existe el Secret `db-cred`", "Secret `db-cred` exists"))
    p = k.get("c0303", "pod", "client")
    t(p, tr("Existe el pod `client`", "Pod `client` exists"))
    if not (s and p): return r
    env = {e["name"]: e for e in p["spec"]["containers"][0].get("env", [])}
    t("secretKeyRef" in env.get("DB_USER", {}).get("valueFrom", {}) and "secretKeyRef" in env.get("DB_PASSWORD", {}).get("valueFrom", {}), tr("Variables vía `secretKeyRef`", "Variables via `secretKeyRef`"))
    rc, out = k.exec("c0303", "client", "printenv DB_PASSWORD")
    t(out == "Sup3rS3cret", tr("DB_PASSWORD correcto dentro del contenedor", "Correct DB_PASSWORD inside the container"))
    rc, out = k.exec("c0303", "client", "printenv DB_USER")
    t(out == "admin", tr("DB_USER correcto", "Correct DB_USER"))
    return r
