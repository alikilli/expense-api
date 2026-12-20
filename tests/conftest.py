import os

# must be set before the app is imported
os.environ.setdefault("SECRET_KEY", "test-secret-key")

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.database import get_session
from app.main import app
from app.rate_limit import attempts, lock


# gives every test its own fresh empty in-memory database
@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)

    def get_test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    yield TestClient(app)
    app.dependency_overrides.clear()


# registers + logs in a user, returns the auth header for requests
@pytest.fixture
def make_user(client):
    def _make(email="a@example.com", password="password123"):
        client.post("/register", json={"email": email, "password": password})
        response = client.post("/login", data={"username": email, "password": password})
        token = response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}

    return _make


# resets the rate limiter before and after every test
@pytest.fixture(autouse=True)
def reset_rate_limiter():
    with lock:
        attempts.clear()

    yield

    with lock:
        attempts.clear()
