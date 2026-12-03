from collections import defaultdict

from sqlalchemy.orm import Session

from app.repositories.customer_repository import CustomerRepository
from app.services.payout_service import PayoutService


class CustomerService:

    # ==========================================================
    # TOP CUSTOMERS
    # ==========================================================

    @staticmethod
    def get_top_customers(
        db: Session,
        n: int = 10,
    ):

        # Fetch all customer-policy-claim records
        rows = CustomerRepository.get_all_customer_claims(db)

        # Fetch claim counts for all customers in ONE query
        claim_counts = CustomerRepository.get_customer_claim_counts(db)

        customer_summary = defaultdict(
            lambda: {
                "customer_id": "",
                "name": "",
                "city": "",
                "state": "",
                "total_claims": 0,
                "total_payout": 0.0,
                "fraud_status": "Normal",
            }
        )

        for customer, policy, claim in rows:

            total_claims = claim_counts.get(
                customer.customer_id,
                0,
            )

            payout_result = PayoutService.calculate_payout(
                customer=customer,
                policy=policy,
                claim=claim,
                total_claims=total_claims,
            )

            current = customer_summary[customer.customer_id]

            current["customer_id"] = customer.customer_id
            current["name"] = customer.name
            current["city"] = customer.city
            current["state"] = customer.state
            current["total_claims"] = total_claims
            current["total_payout"] += payout_result["payout"]
            current["fraud_status"] = payout_result["fraud_status"]

        result = sorted(
            customer_summary.values(),
            key=lambda customer: customer["total_payout"],
            reverse=True,
        )

        return result[:n]
