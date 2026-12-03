from .conftest import get_client

client = get_client()


def test_top_customers():

    response = client.get("/customers/top?n=5")

    assert response.status_code == 200

    assert isinstance(
        response.json(),
        list,
    )
