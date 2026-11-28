def check(k):
    p = k.pod("lab-0103", "migrate")
    if not p:
        return [(False, "Existe el pod `migrate`")]
    cmd = p.spec.containers[0].command or p.spec.containers[0].args
    return [
        (cmd is not None and "echo migrated" in " ".join(cmd), "El comando del contenedor no se ha cambiado"),
        (p.spec.restart_policy != "Always", f"restartPolicy distinta de Always (actual: {p.spec.restart_policy})"),
        (p.status.phase == "Succeeded", f"Fase Succeeded (actual: {p.status.phase})"),
        (all(c.restart_count == 0 for c in (p.status.container_statuses or [])), "Sin reinicios"),
    ]
