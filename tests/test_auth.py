from datetime import datetime, timedelta, timezone

import jwt

from app.security import SECRET_KEY, ALGORITHM


def test_register_success(client):
    response = client.post("/register", json={"email": "a@example.com", "password": "password123"})
    assert response.status_code == 201
    assert response.json()["email"] == "a@example.com"
    # the password or hash must never come back
    assert "password" not in response.text
    assert "hashed_password" not in response.text


def test_register_duplicate_email(client):
    body = {"email": "a@example.com", "password": "password123"}
    client.post("/register", json=body)
    response = client.post("/register", json=body)
    assert response.status_code == 400


def test_register_missing_password(client):
    response = client.post("/register", json={"email": "a@example.com"})
    assert response.status_code == 422


def test_login_success(client):
    client.post("/register", json={"email": "a@example.com", "password": "password123"})
    response = client.post("/login", data={"username": "a@example.com", "password": "password123"})
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["access_token"]


def test_login_wrong_password(client):
    client.post("/register", json={"email": "a@example.com", "password": "password123"})
    response = client.post("/login", data={"username": "a@example.com", "password": "wrongpass"})
    assert response.status_code == 401


def test_login_unknown_email(client):
    response = client.post("/login", data={"username": "nobody@example.com", "password": "password123"})
    assert response.status_code == 401


def test_me_without_token(client):
    assert client.get("/me").status_code == 401


def test_me_with_valid_token(client, make_user):
    headers = make_user()
    response = client.get("/me", headers=headers)
    assert response.status_code == 200
    assert response.json()["email"] == "a@example.com"


def test_garbage_token_rejected(client):
    response = client.get("/me", headers={"Authorization": "Bearer not-a-real-token"})
    assert response.status_code == 401


def test_expired_token_rejected(client, make_user):
    make_user()
    expired = jwt.encode(
        {"sub": "1", "exp": datetime.now(timezone.utc) - timedelta(minutes=1)},
        SECRET_KEY,
        algorithm=ALGORITHM,
    )
    response = client.get("/me", headers={"Authorization": f"Bearer {expired}"})
    assert response.status_code == 401


def test_token_signed_with_wrong_key_rejected(client, make_user):
    make_user()
    forged = jwt.encode(
        {"sub": "1", "exp": datetime.now(timezone.utc) + timedelta(minutes=5)},
        "some-other-key",
        algorithm=ALGORITHM,
    )
    response = client.get("/me", headers={"Authorization": f"Bearer {forged}"})
    assert response.status_code == 401
