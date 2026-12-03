from pathlib import Path

from .conftest import get_client

client = get_client()


def test_upload():

    base = Path("sample_data")

    customer = base / "customer.csv"
    policy = base / "policy.csv"
    claims = base / "claims.csv"

    if not (customer.exists() and policy.exists() and claims.exists()):
        return

    with (
        open(customer, "rb") as customer_file,
        open(policy, "rb") as policy_file,
        open(claims, "rb") as claims_file,
    ):

        response = client.post(
            "/upload",
            files={
                "customer_file": (
                    "customer.csv",
                    customer_file,
                    "text/csv",
                ),
                "policy_file": (
                    "policy.csv",
                    policy_file,
                    "text/csv",
                ),
                "claim_file": (
                    "claims.csv",
                    claims_file,
                    "text/csv",
                ),
            },
        )

    assert response.status_code in [
        200,
        201,
    ]
