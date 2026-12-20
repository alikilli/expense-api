from app import rate_limit


# checks that repeated login attempts are blocked
def test_login_rate_limit(client):
    for _ in range(5):
        response = client.post(
            "/login",
            data={"username": "test@example.com", "password": "wrong"},
        )
        assert response.status_code == 401

    response = client.post(
        "/login",
        data={"username": "test@example.com", "password": "wrong"},
    )

    assert response.status_code == 429
    assert int(response.headers["Retry-After"]) > 0


# checks that login becomes available after the window expires
def test_rate_limit_expiry(client, monkeypatch):
    now = [100.0]
    monkeypatch.setattr(rate_limit, "monotonic", lambda: now[0])

    for _ in range(5):
        response = client.post(
            "/login",
            data={"username": "test@example.com", "password": "wrong"},
        )
        assert response.status_code == 401

    now[0] += 61

    response = client.post(
        "/login",
        data={"username": "test@example.com", "password": "wrong"},
    )

    assert response.status_code == 401


# checks that rate limiting does not block other endpoints
def test_rate_limit_other_endpoints(client):
    for _ in range(6):
        client.post(
            "/login",
            data={"username": "test@example.com", "password": "wrong"},
        )

    assert client.get("/health").status_code == 200
