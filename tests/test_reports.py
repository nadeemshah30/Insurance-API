from .conftest import get_client

client = get_client()


def test_state_report():

    response = client.get("/reports/state")

    assert response.status_code == 200

    assert isinstance(
        response.json(),
        list,
    )


def test_city_report():

    response = client.get("/reports/cities")

    assert response.status_code == 200


def test_cause_report():

    response = client.get("/reports/causes")

    assert response.status_code == 200
