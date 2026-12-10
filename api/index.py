import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PYTHON_LOCAL_DIR = os.path.join(ROOT_DIR, "python_local")
if PYTHON_LOCAL_DIR not in sys.path:
    sys.path.insert(0, PYTHON_LOCAL_DIR)

from app import create_app  # noqa: E402

app = create_app()
