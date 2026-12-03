from datetime import date

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories.claim_repository import ClaimRepository
from app.services.payout_service import PayoutService


class ClaimService:

    # ==========================================================
    # GET SINGLE CLAIM
    # ==========================================================

    @staticmethod
    def get_claim(
        db: Session,
        claim_id: str,
    ):

        result = ClaimRepository.get_claim_details(
            db=db,
            claim_id=claim_id,
        )

        if result is None:

            raise HTTPException(
                status_code=404,
                detail="Claim not found.",
            )

        claim, policy, customer = result

        total_claims = ClaimRepository.get_customer_claim_count(
            db=db,
            customer_id=customer.customer_id,
        )

        payout_result = PayoutService.calculate_payout(
            customer=customer,
            policy=policy,
            claim=claim,
            total_claims=total_claims,
        )

        return {
            "customer": {
                "customer_id": customer.customer_id,
                "name": customer.name,
                "age": customer.age,
                "city": customer.city,
                "state": customer.state,
            },
            "policy": {
                "policy_id": policy.policy_id,
                "policy_issue_date": str(policy.policy_issue_date),
                "coverage_limit": float(policy.coverage_limit),
                "deductible": float(policy.deductible),
                "state": policy.state,
            },
            "claim": {
                "claim_id": claim.claim_id,
                "loss_date": str(claim.loss_date),
                "loss_amount": float(claim.loss_amount),
                "cause": claim.cause,
            },
            "payout": payout_result["payout"],
            "fraud_status": payout_result["fraud_status"],
        }

    # ==========================================================
    # SEARCH CLAIMS
    # ==========================================================

    @staticmethod
    def search_claims(
        db: Session,
        city: str | None = None,
        state: str | None = None,
        cause: str | None = None,
        start_date: date | None = None,
        end_date: date | None = None,
        min_payout: float | None = None,
        max_payout: float | None = None,
        sort_by: str = "loss_date",
        order: str = "asc",
    ):

        rows = ClaimRepository.search_claims(
            db=db,
            city=city,
            state=state,
            cause=cause,
            start_date=start_date,
            end_date=end_date,
            sort_by=sort_by,
            order=order,
        )

        response = []

        for claim, policy, customer in rows:

            total_claims = ClaimRepository.get_customer_claim_count(
                db=db,
                customer_id=customer.customer_id,
            )

            payout_result = PayoutService.calculate_payout(
                customer=customer,
                policy=policy,
                claim=claim,
                total_claims=total_claims,
            )

            payout = payout_result["payout"]

            # ----------------------------------------
            # Minimum Payout Filter
            # ----------------------------------------

            if min_payout is not None and payout < min_payout:

                continue

            # ----------------------------------------
            # Maximum Payout Filter
            # ----------------------------------------

            if max_payout is not None and payout > max_payout:

                continue

            response.append(
                {
                    "customer": {
                        "customer_id": customer.customer_id,
                        "name": customer.name,
                        "city": customer.city,
                        "state": customer.state,
                    },
                    "policy": {
                        "policy_id": policy.policy_id,
                        "coverage_limit": float(policy.coverage_limit),
                    },
                    "claim": {
                        "claim_id": claim.claim_id,
                        "loss_date": str(claim.loss_date),
                        "loss_amount": float(claim.loss_amount),
                        "cause": claim.cause,
                    },
                    "payout": payout,
                    "fraud_status": payout_result["fraud_status"],
                }
            )

        return response
