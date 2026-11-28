def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    c = k.get("c0408", "certificate", "web-tls")
    t(c, "Existe el Certificate `web-tls`")
    if not c: return r
    s = c["spec"]
    t(s.get("dnsNames") == ["web.lab.local"], f"dnsNames web.lab.local (actual: {s.get('dnsNames')})")
    t(s["issuerRef"]["name"] == "lab-ca" and s["issuerRef"].get("kind") == "ClusterIssuer", "Emitido por ClusterIssuer lab-ca")
    t(s.get("secretName") == "web-tls", "secretName web-tls")
    t(s.get("duration") in ("24h", "24h0m0s") and s.get("renewBefore") in ("8h", "8h0m0s"), f"duration 24h y renewBefore 8h (actual: {s.get('duration')}/{s.get('renewBefore')})")
    ready = [x for x in c.get("status", {}).get("conditions", []) if x["type"] == "Ready"]
    t(ready and ready[0]["status"] == "True", "Certificate Ready")
    sec = k.get("c0408", "secret", "web-tls")
    t(sec and "tls.crt" in sec.get("data", {}), "El Secret contiene tls.crt")
    return r
