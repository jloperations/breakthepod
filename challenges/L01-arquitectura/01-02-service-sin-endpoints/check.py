from k8slab.engine import tr


def check(k):
    ns = "lab-0102"
    res = []
    d = k.apps.read_namespaced_deployment("api", ns)
    res.append(((d.spec.template.metadata.labels or {}) == {"app": "api"}, tr("El deployment `api` no se ha tocado", "Deployment `api` has not been touched")))
    ep = k.core.list_namespaced_endpoints(ns, field_selector="metadata.name=api").items
    addrs = sum(len(s.addresses or []) for e in ep for s in (e.subsets or []))
    res.append((addrs >= 2, tr(f"El servicio `api` tiene endpoints (actuales: {addrs}, esperados: 2)", f"Service `api` has endpoints (current: {addrs}, expected: 2)")))
    return res
