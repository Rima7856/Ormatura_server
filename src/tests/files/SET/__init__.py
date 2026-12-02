from src.tests.files.SET.change_to_debug import debug_settings
from fastapi.testclient import TestClient
from src.app.main import app

if debug_settings:
    client = TestClient(app)
else:
    raise RuntimeError("Tests can only run with TESTING=True")
