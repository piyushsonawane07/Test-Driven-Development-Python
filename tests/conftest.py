import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import os, sys
# Ensure the project root is on sys.path so `from src.main import app` works
# regardless of how pytest is invoked or which working directory the test
# runner uses. This mirrors how running `python -m` or installing the package
# would make `src` importable.
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src.main import app
from src.database import Base, get_db


# Use a test database (in-memory SQLite)
# Use a SQLite in-memory database that can be shared across connections
# by using StaticPool and disabling check_same_thread. This lets TestClient
# and the test DB session see the same in-memory database.
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Override the get_db dependency
def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="function")
def client():
    # Recreate database schema before each test
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    Base.metadata.drop_all(bind=engine)