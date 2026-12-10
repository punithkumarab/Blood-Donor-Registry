import importlib.util
import os
import sys

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
PYTHON_LOCAL_DIR = os.path.join(ROOT_DIR, "python_local")
if PYTHON_LOCAL_DIR not in sys.path:
    sys.path.insert(0, PYTHON_LOCAL_DIR)

_spec = importlib.util.spec_from_file_location(
    "python_local_app",
    os.path.join(PYTHON_LOCAL_DIR, "app.py"),
)
assert _spec is not None and _spec.loader is not None
_mod = importlib.util.module_from_spec(_spec)
sys.modules["python_local_app"] = _mod
_spec.loader.exec_module(_mod)

app = _mod.create_app()
