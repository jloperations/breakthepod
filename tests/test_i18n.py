"""Idioma: español por defecto, `k8slab lang` lo cambia y la variable de entorno manda."""
import os, subprocess, sys, tempfile
from pathlib import Path
os.environ["K8SLAB_HOME"] = tempfile.mkdtemp()   # no tocar el progreso real
os.environ.pop("K8SLAB_LANG", None)
R = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(R / "cli")]
from k8slab import engine as E


def cli(*a):
    env = {**os.environ, "PYTHONPATH": str(R / "cli"), "COLUMNS": "200"}
    return subprocess.run([sys.executable, "-m", "k8slab.main", *a], capture_output=True, text=True, env=env, timeout=30)


assert E.lang() == "es" and E.tr("hola", "hi") == "hola"
assert cli("lang", "fr").returncode == 1 and E.lang() == "es"
assert "English" in cli("lang", "en").stdout and E.tr("hola", "hi") == "hi"
assert "How to earn it" in cli("badges").stdout
os.environ["K8SLAB_LANG"] = "es"
assert E.lang() == "es" and "Cómo se gana" in cli("badges").stdout
print("ok test_i18n")
