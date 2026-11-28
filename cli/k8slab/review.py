"""Reviewer senior de manifests (reglas deterministas): seguridad, recursos, probes y buenas prácticas."""
import re, subprocess
from pathlib import Path
import yaml
from rich.console import Console
from rich.table import Table

con = Console()
WORKLOADS = {"Deployment", "StatefulSet", "DaemonSet", "Job", "CronJob", "Pod", "ReplicaSet"}
SECRET_RE = re.compile(r"(PASS(WORD)?|SECRET|TOKEN|API_?KEY|PRIVATE_?KEY)", re.I)


def load(path):
    p = Path(path)
    if (p / "Chart.yaml").exists():
        out = subprocess.run(["helm", "template", "review", str(p)], capture_output=True, text=True)
        if out.returncode:
            return [], [("HIGH", str(p), "`helm template` falla: " + out.stderr.strip()[:120])]
        return [d for d in yaml.safe_load_all(out.stdout) if d], []
    files = [p] if p.is_file() else sorted(list(p.rglob("*.yaml")) + list(p.rglob("*.yml")))
    docs = []
    for f in files:
        try:
            docs += [d for d in yaml.safe_load_all(f.read_text()) if isinstance(d, dict)]
        except yaml.YAMLError as e:
            return docs, [("HIGH", str(f), f"YAML inválido: {e}")]
    return docs, []


def pod_spec(d):
    k = d["kind"]
    if k == "Pod":
        return d["spec"]
    if k == "CronJob":
        return d["spec"]["jobTemplate"]["spec"]["template"]["spec"]
    return d["spec"]["template"]["spec"]


def review_doc(d):
    f, kind, name = [], d.get("kind"), d.get("metadata", {}).get("name", "?")
    who = f"{kind}/{name}"
    if kind == "Service" and d["spec"].get("type") in ("NodePort", "LoadBalancer"):
        f.append(("LOW", who, f"Service {d['spec']['type']}: ¿hace falta exponerlo fuera del clúster? Valora Gateway/Ingress."))
    if kind not in WORKLOADS:
        return f
    spec = pod_spec(d)
    if spec.get("hostNetwork") or spec.get("hostPID"):
        f.append(("HIGH", who, "hostNetwork/hostPID: el pod comparte namespaces con el nodo."))
    if kind in ("Deployment", "StatefulSet") and d["spec"].get("replicas", 1) < 2:
        f.append(("LOW", who, "1 réplica: sin alta disponibilidad (usa ≥2 y PodDisruptionBudget)."))
    psc = spec.get("securityContext", {})
    for c in spec.get("containers", []) + spec.get("initContainers", []):
        cn = f"{who}/{c['name']}"
        img = c.get("image", "")
        if ":" not in img.split("/")[-1] or img.endswith(":latest"):
            f.append(("HIGH", cn, f"Imagen sin tag fijo ('{img}'): usa un tag inmutable o un digest."))
        r = c.get("resources", {})
        if not r.get("requests"):
            f.append(("MEDIUM", cn, "Sin `resources.requests`: el scheduler y el HPA van a ciegas."))
        if not r.get("limits", {}).get("memory"):
            f.append(("MEDIUM", cn, "Sin límite de memoria: un leak puede tumbar el nodo."))
        sc = c.get("securityContext", {})
        if sc.get("privileged"):
            f.append(("HIGH", cn, "Contenedor privileged."))
        if sc.get("allowPrivilegeEscalation") is not False:
            f.append(("MEDIUM", cn, "Falta `allowPrivilegeEscalation: false`."))
        if not (sc.get("runAsNonRoot") or psc.get("runAsNonRoot") or sc.get("runAsUser") or psc.get("runAsUser")):
            f.append(("MEDIUM", cn, "No fuerza `runAsNonRoot`: puede correr como root."))
        if not sc.get("readOnlyRootFilesystem"):
            f.append(("LOW", cn, "Considera `readOnlyRootFilesystem: true`."))
        if "ALL" not in sc.get("capabilities", {}).get("drop", []):
            f.append(("LOW", cn, "No elimina capabilities (`drop: [ALL]`)."))
        for e in c.get("env", []):
            if "value" in e and SECRET_RE.search(e["name"]):
                f.append(("HIGH", cn, f"`{e['name']}` en claro en el manifiesto: usa un Secret."))
        if kind in ("Deployment", "StatefulSet", "DaemonSet"):
            if not c.get("readinessProbe"):
                f.append(("MEDIUM", cn, "Sin readinessProbe: recibirá tráfico antes de estar listo."))
            if not c.get("livenessProbe"):
                f.append(("LOW", cn, "Sin livenessProbe."))
    return f


def run(path):
    docs, findings = load(path)
    for d in docs:
        findings += review_doc(d)
    order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    findings.sort(key=lambda x: order[x[0]])
    if not findings:
        con.print("[green]Sin hallazgos. 👌[/]"); return 0
    t = Table("Sev", "Recurso", "Hallazgo")
    col = {"HIGH": "red", "MEDIUM": "yellow", "LOW": "cyan"}
    for sev, who, msg in findings:
        t.add_row(f"[{col[sev]}]{sev}[/]", who, msg)
    con.print(t)
    high = sum(1 for f in findings if f[0] == "HIGH")
    con.print(f"{len(findings)} hallazgos ({high} HIGH).")
    return 1 if high else 0
