class PayoutService:

    @staticmethod
    def calculate_payout(
        customer,
        policy,
        claim,
        total_claims: int,
    ):

        payout = float(claim.loss_amount)

        payout = min(
            payout,
            float(policy.coverage_limit),
        )

        if customer.age < 18:
            payout *= 0.5

        if claim.cause.lower() == "flood" and policy.state.lower() == "california":
            payout -= payout * 0.10

        payout = max(
            payout,
            0,
        )

        fraud_status = "Potential Fraud" if total_claims > 5 else "Normal"

        return {
            "payout": round(
                payout,
                2,
            ),
            "fraud_status": fraud_status,
        }
