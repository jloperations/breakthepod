"""Cada reto traducido está completo: mismos bloques de código y el check importa en los dos idiomas."""
import importlib.util, os, re, sys, tempfile
from pathlib import Path
os.environ["K8SLAB_HOME"] = tempfile.mkdtemp()   # no tocar el progreso real
R = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(R / "cli")]
from k8slab import engine as E

blocks = lambda s: re.findall(r"```.*?```", s, re.S)
translated = [c for c in E.all_challenges() if "title_en" in c.meta]
for c in translated:
    es = {n: (c.path / f"{n}.md").read_text() for n in ("README", "hints", "solution")}
    en = {n: (c.path / f"{n}.en.md").read_text() for n in es}
    assert blocks(es["solution"]) == blocks(en["solution"]), c.id
    assert es["hints"].count("## ") == en["hints"].count("## "), c.id
    assert es["README"].count("\n## ") == en["README"].count("\n## "), c.id
    spec = importlib.util.spec_from_file_location("chk", c.path / "check.py")
    spec.loader.exec_module(importlib.util.module_from_spec(spec))
print(f"ok test_i18n_content ({len(translated)}/{len(E.all_challenges())} retos en inglés)")
