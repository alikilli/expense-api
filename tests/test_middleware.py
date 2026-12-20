import json
from uuid import UUID


# checks that each request gets a unique id
def test_request_id(client):
    first = client.get("/health")
    second = client.get("/health")

    assert first.status_code == 200
    assert second.status_code == 200
    UUID(first.headers["X-Request-ID"])
    UUID(second.headers["X-Request-ID"])
    assert first.headers["X-Request-ID"] != second.headers["X-Request-ID"]


# checks that failed requests also get an id
def test_failed_request_id(client):
    response = client.get("/me")

    assert response.status_code == 401
    assert "X-Request-ID" in response.headers


# checks that structured logs contain the correct information
def test_request_logging(client, caplog):
    with caplog.at_level("INFO", logger="uvicorn.error"):
        response = client.get("/health")

    logs = [
        json.loads(record.message)
        for record in caplog.records
        if record.message.startswith('{"event": "http_request"')
    ]

    assert len(logs) == 1
    assert logs[0]["method"] == "GET"
    assert logs[0]["path"] == "/health"
    assert logs[0]["status_code"] == 200
    assert logs[0]["duration_ms"] >= 0
    assert logs[0]["request_id"] == response.headers["X-Request-ID"]
