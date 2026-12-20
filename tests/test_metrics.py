# checks that authorised requests can access metrics
def test_metrics(client, monkeypatch):
    monkeypatch.setenv("METRICS_API_KEY", "test-monitoring-key")
    client.get("/health")

    response = client.get(
        "/metrics",
        headers={"X-Metrics-Key": "test-monitoring-key"},
    )

    assert response.status_code == 200
    assert "http_requests_total" in response.text
    assert 'handler="/health"' in response.text
    assert "http_request_duration_seconds" in response.text


# checks that unauthorised requests are blocked
def test_metrics_unauthorised(client, monkeypatch):
    monkeypatch.setenv("METRICS_API_KEY", "test-monitoring-key")

    assert client.get("/metrics").status_code == 403

    response = client.get(
        "/metrics",
        headers={"X-Metrics-Key": "wrong-key"},
    )

    assert response.status_code == 403


# denies access if no monitoring key is configured
def test_metrics_missing_config(client, monkeypatch):
    monkeypatch.delenv("METRICS_API_KEY", raising=False)

    assert client.get("/metrics").status_code == 403
