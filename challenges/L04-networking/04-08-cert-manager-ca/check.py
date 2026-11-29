from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    c = k.get("c0408", "certificate", "web-tls")
    t(c, tr("Existe el Certificate `web-tls`", "Certificate `web-tls` exists"))
    if not c: return r
    s = c["spec"]
    t(s.get("dnsNames") == ["web.lab.local"], tr(f"dnsNames web.lab.local (actual: {s.get('dnsNames')})", f"dnsNames web.lab.local (current: {s.get('dnsNames')})"))
    t(s["issuerRef"]["name"] == "lab-ca" and s["issuerRef"].get("kind") == "ClusterIssuer", tr("Emitido por ClusterIssuer lab-ca", "Issued by ClusterIssuer lab-ca"))
    t(s.get("secretName") == "web-tls", "secretName web-tls")
    t(s.get("duration") in ("24h", "24h0m0s") and s.get("renewBefore") in ("8h", "8h0m0s"), tr(f"duration 24h y renewBefore 8h (actual: {s.get('duration')}/{s.get('renewBefore')})", f"duration 24h and renewBefore 8h (current: {s.get('duration')}/{s.get('renewBefore')})"))
    ready = [x for x in c.get("status", {}).get("conditions", []) if x["type"] == "Ready"]
    t(ready and ready[0]["status"] == "True", "Certificate Ready")
    sec = k.get("c0408", "secret", "web-tls")
    t(sec and "tls.crt" in sec.get("data", {}), tr("El Secret contiene tls.crt", "The Secret contains tls.crt"))
    return r
