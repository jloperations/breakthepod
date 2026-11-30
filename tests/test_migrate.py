"""El progreso de la versión anterior se copia una sola vez, sin pisar el nuevo ni borrar el viejo."""
import os, sys, tempfile
from pathlib import Path
os.environ["BTP_HOME"] = tempfile.mkdtemp()
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cli"))
from btp import engine as E

t = Path(tempfile.mkdtemp()); old, new = t / "old", t / "new"
E.migrate(old, new); assert not new.exists()                 # sin versión anterior no crea nada
old.mkdir(); (old / "state.db").write_text("v1")
E.migrate(old, new); assert (new / "state.db").read_text() == "v1" and old.exists()
(new / "state.db").write_text("v2"); E.migrate(old, new)
assert (new / "state.db").read_text() == "v2"
print("ok test_migrate")
