from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.cors import configure_cors


# checks that security headers are included
def test_security_headers(client):
    response = client.get("/health")

    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert response.headers["Referrer-Policy"] == "no-referrer"
    assert "camera=()" in response.headers["Permissions-Policy"]


# checks that cors rejects unapproved origins
def test_cors_blocked_origin(client):
    response = client.options(
        "/transactions",
        headers={
            "Origin": "https://unapproved.example.com",
            "Access-Control-Request-Method": "POST",
        },
    )

    assert response.status_code == 400
    assert "Access-Control-Allow-Origin" not in response.headers


# checks that configured origins are allowed
def test_cors_allowed_origin(monkeypatch):
    monkeypatch.setenv("ALLOWED_ORIGINS", "https://frontend.example.com")

    test_app = FastAPI()
    configure_cors(test_app)

    with TestClient(test_app) as client:
        response = client.options(
            "/transactions",
            headers={
                "Origin": "https://frontend.example.com",
                "Access-Control-Request-Method": "POST",
            },
        )

    assert response.status_code == 200
    assert (
        response.headers["Access-Control-Allow-Origin"]
        == "https://frontend.example.com"
    )
