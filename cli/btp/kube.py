import json, subprocess
from kubernetes import client, config
from kubernetes.client.rest import ApiException

from .engine import CONTEXT


class Kube:
    """Atajo para los check.py: k.core, k.apps, k.get_pod(...)"""
    def __init__(self):
        config.load_kube_config(context=CONTEXT)
        self.core = client.CoreV1Api()
        self.apps = client.AppsV1Api()

    def pod(self, ns, name):
        try:
            return self.core.read_namespaced_pod(name, ns)
        except ApiException as e:
            if e.status == 404:
                return None
            raise

    # --- atajos para check.py (devuelven dicts, menos verboso que el cliente) ---
    def sh(self, cmd, timeout=30):
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
        return r.returncode, (r.stdout + r.stderr).strip()

    def get(self, ns, kind, name=""):
        """kubectl get -o json -> dict (o None si no existe)."""
        n = f"-n {ns}" if ns else ""
        rc, out = self.sh(f"kubectl --context {CONTEXT} get {kind} {name} {n} -o json 2>/dev/null")
        return json.loads(out) if rc == 0 else None

    def exec(self, ns, pod, cmd, timeout=20):
        return self.sh(f"kubectl --context {CONTEXT} exec -n {ns} {pod} -- {cmd}", timeout)

    def docker(self, name):
        rc, out = self.sh(f"docker inspect {name}")
        return json.loads(out)[0] if rc == 0 else None
