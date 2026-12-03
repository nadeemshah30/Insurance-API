from collections import defaultdict

from sqlalchemy.orm import Session

from app.repositories.customer_repository import CustomerRepository
from app.repositories.report_repository import ReportRepository
from app.services.payout_service import PayoutService


class ReportService:

    # ==========================================================
    # STATE REPORT
    # ==========================================================

    @staticmethod
    def get_state_report(
        db: Session,
    ):

        rows = CustomerRepository.get_all_customer_claims(db)

        claim_counts = CustomerRepository.get_customer_claim_counts(db)

        report = defaultdict(
            lambda: {
                "state": "",
                "total_claims": 0,
                "average_payout": 0,
                "maximum_payout": 0,
                "total_payout": 0,
            }
        )

        for customer, policy, claim in rows:
            payout = PayoutService.calculate_payout(
                customer,
                policy,
                claim,
                claim_counts.get(
                    customer.customer_id,
                    0,
                ),
            )["payout"]

            state = customer.state

            report[state]["state"] = state
            report[state]["total_claims"] += 1
            report[state]["total_payout"] += payout
            report[state]["maximum_payout"] = max(
                report[state]["maximum_payout"],
                payout,
            )

        for state in report:
            report[state]["average_payout"] = round(
                report[state]["total_payout"] / report[state]["total_claims"],
                2,
            )

            report[state]["total_payout"] = round(
                report[state]["total_payout"],
                2,
            )

        return list(
            sorted(
                report.values(),
                key=lambda x: x["total_payout"],
                reverse=True,
            )
        )

    # ==========================================================
    # CITY REPORT
    # ==========================================================

    @staticmethod
    def get_top_cities(
        db: Session,
    ):

        return ReportRepository.get_top_cities_by_payout(db)

    # ==========================================================
    # CAUSE REPORT
    # ==========================================================

    @staticmethod
    def get_cause_report(
        db: Session,
    ):

        return ReportRepository.get_average_payout_by_cause(db)
