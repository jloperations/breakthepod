from k8slab.engine import tr


def check(k):
    p = k.pod("lab-0103", "migrate")
    if not p:
        return [(False, tr("Existe el pod `migrate`", "Pod `migrate` exists"))]
    cmd = p.spec.containers[0].command or p.spec.containers[0].args
    return [
        (cmd is not None and "echo migrated" in " ".join(cmd), tr("El comando del contenedor no se ha cambiado", "The container command has not been changed")),
        (p.spec.restart_policy != "Always", tr(f"restartPolicy distinta de Always (actual: {p.spec.restart_policy})", f"restartPolicy other than Always (current: {p.spec.restart_policy})")),
        (p.status.phase == "Succeeded", tr(f"Fase Succeeded (actual: {p.status.phase})", f"Phase Succeeded (current: {p.status.phase})")),
        (all(c.restart_count == 0 for c in (p.status.container_statuses or [])), tr("Sin reinicios", "No restarts")),
    ]
