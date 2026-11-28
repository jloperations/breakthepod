"""Tutor socrático (modo offline): lee el estado y formula preguntas guía, sin dar la solución."""
import json, subprocess
from . import engine as E


def _kc(*a):
    r = subprocess.run(["kubectl", "--context", E.CONTEXT, *a], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def observe(namespaces):
    obs = []
    for ns in namespaces:
        pods = json.loads(_kc("get", "pods", "-n", ns, "-o", "json") or '{"items":[]}')["items"]
        for p in pods:
            n = p["metadata"]["name"]
            ph = p["status"].get("phase")
            cs = p["status"].get("containerStatuses", [])
            for c in cs:
                w = c.get("state", {}).get("waiting", {}).get("reason")
                if w: obs.append(("waiting", ns, n, w))
                lt = c.get("lastState", {}).get("terminated", {})
                if lt.get("reason"): obs.append(("terminated", ns, n, lt["reason"]))
                if c.get("restartCount", 0) > 2: obs.append(("restarts", ns, n, str(c["restartCount"])))
                if ph == "Running" and not c.get("ready"): obs.append(("notready", ns, n, ""))
            if ph == "Pending": obs.append(("pending", ns, n, ""))
        for s in json.loads(_kc("get", "svc", "-n", ns, "-o", "json") or '{"items":[]}')["items"]:
            n = s["metadata"]["name"]
            es = json.loads(_kc("get", "endpointslices", "-n", ns, "-l", f"kubernetes.io/service-name={n}", "-o", "json") or '{"items":[]}')["items"]
            if s["spec"].get("selector") and not any((e["conditions"].get("ready")) for x in es for e in (x.get("endpoints") or [])):
                obs.append(("noendpoints", ns, n, ""))
    return obs


Q = {
    "waiting": "El pod {n} está en espera ({r}). ¿Qué te dicen los *Events* de `kubectl describe pod {n} -n {ns}`? ¿Qué fase del arranque falla?",
    "terminated": "El contenedor de {n} terminó antes con motivo '{r}'. ¿Qué significa ese código? ¿Cómo comprobarías cuánto consume o qué dicen sus logs anteriores (`--previous`)?",
    "restarts": "{n} acumula {r} reinicios. ¿Quién los provoca: la aplicación, una sonda o el kernel? ¿Dónde lo verías?",
    "notready": "{n} está Running pero no Ready. ¿Qué sonda decide eso y qué está comprobando exactamente?",
    "pending": "{n} sigue Pending. ¿Qué dice el scheduler en los eventos? ¿Hay recursos, taints, afinidades o volúmenes implicados?",
    "noendpoints": "El Service {n} no tiene endpoints listos. ¿Qué une un Service con sus pods? Compara los dos lados.",
}


def hint_ai(namespaces, level):
    obs = observe(namespaces)
    if not obs:
        return ["No veo síntomas evidentes en los namespaces del reto. ¿Qué esperas que ocurra y qué comando te lo confirmaría?"]
    out = [Q[k].format(ns=ns, n=n, r=r) for k, ns, n, r in obs[: max(1, level)]]
    return out
