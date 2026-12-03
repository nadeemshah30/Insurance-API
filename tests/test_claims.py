from .conftest import get_client

client = get_client()


def test_invalid_claim():

    response = client.get("/claims/INVALID123")

    assert response.status_code in [
        404,
        400,
    ]
