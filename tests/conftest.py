import os
import sys
import pytest
from fastapi.testclient import TestClient

# Ensure the project root is on sys.path so `from src.main import app` works
# regardless of how pytest is invoked or which working directory the test
# runner uses. This mirrors how running `python -m` or installing the package
# would make `src` importable.
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src.main import app

@pytest.fixture
def client():
    return TestClient(app)