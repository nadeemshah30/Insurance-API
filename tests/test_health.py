from .conftest import get_client

client = get_client()


def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    body = response.json()

    assert body["status"] == "healthy"

    assert body["database"] in [
        "connected",
        "disconnected",
    ]

    assert "uptime" in body
