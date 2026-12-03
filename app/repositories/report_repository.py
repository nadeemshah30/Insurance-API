from sqlalchemy import text
from sqlalchemy.orm import Session


class ReportRepository:

    # ==========================================================
    # RAW SQL QUERY 1
    # STATE REPORT
    # ==========================================================

    @staticmethod
    def get_state_report(
        db: Session,
    ):
        query = text("""
            SELECT
                c.state AS state,
                COUNT(cl.claim_id) AS total_claims,
                AVG(cl.loss_amount) AS average_loss_amount,
                MAX(cl.loss_amount) AS maximum_loss_amount,
                SUM(cl.loss_amount) AS total_loss_amount
            FROM customers c
            INNER JOIN policies p
                ON c.customer_id = p.customer_id
            INNER JOIN claims cl
                ON p.policy_id = cl.policy_id
            GROUP BY c.state
            ORDER BY total_loss_amount DESC
            """)

        result = db.execute(query)

        return result.mappings().all()

    # ==========================================================
    # RAW SQL QUERY 2
    # TOP CITIES BY TOTAL CLAIM AMOUNT
    # ==========================================================

    @staticmethod
    def get_top_cities_by_payout(
        db: Session,
    ):
        query = text("""
            SELECT
                c.city,
                COUNT(cl.claim_id) AS total_claims,
                SUM(cl.loss_amount) AS total_payout
            FROM customers c
            INNER JOIN policies p
                ON c.customer_id = p.customer_id
            INNER JOIN claims cl
                ON p.policy_id = cl.policy_id
            GROUP BY c.city
            ORDER BY total_payout DESC
            """)

        result = db.execute(query)

        return result.mappings().all()

    # ==========================================================
    # RAW SQL QUERY 3
    # AVERAGE CLAIM AMOUNT BY CAUSE
    # ==========================================================

    @staticmethod
    def get_average_payout_by_cause(
        db: Session,
    ):

        query = text("""
            SELECT
                cause,
                COUNT(*) AS total_claims,
                AVG(loss_amount) AS average_payout,
                MAX(loss_amount) AS maximum_payout,
                SUM(loss_amount) AS total_payout
            FROM claims
            GROUP BY cause
            ORDER BY total_payout DESC
            """)

        result = db.execute(query)

        return result.mappings().all()
