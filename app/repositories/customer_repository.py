from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.claim import Claim
from app.models.customer import Customer
from app.models.policy import Policy


class CustomerRepository:

    @staticmethod
    def insert_customers(
        db: Session,
        dataframe,
    ):
        inserted = 0
        for _, row in dataframe.iterrows():
            customer = Customer(
                customer_id=row["customer_id"],
                name=row["name"],
                age=int(row["age"]),
                city=row["city"],
                state=row["state"],
            )

            db.merge(customer)

            inserted += 1

        db.commit()

        return inserted

    # ==========================================================
    # FETCH ALL CUSTOMER CLAIM DATA
    # ==========================================================

    @staticmethod
    def get_all_customer_claims(
        db: Session,
    ):
        return (
            db.query(
                Customer,
                Policy,
                Claim,
            )
            .join(
                Policy,
                Customer.customer_id == Policy.customer_id,
            )
            .join(
                Claim,
                Policy.policy_id == Claim.policy_id,
            )
            .all()
        )

    # ==========================================================
    # FETCH CLAIM COUNT OF ALL CUSTOMERS
    # SINGLE QUERY (NO N+1)
    # ==========================================================

    @staticmethod
    def get_customer_claim_counts(
        db: Session,
    ):
        rows = (
            db.query(
                Policy.customer_id,
                func.count(Claim.claim_id).label("claim_count"),
            )
            .join(
                Claim,
                Policy.policy_id == Claim.policy_id,
            )
            .group_by(
                Policy.customer_id,
            )
            .all()
        )

        return {row.customer_id: row.claim_count for row in rows}

    # ==========================================================
    # OPTIONAL
    # SINGLE CUSTOMER CLAIM COUNT
    # Used by Claim Details API
    # ==========================================================

    @staticmethod
    def get_customer_claim_count(
        db: Session,
        customer_id: str,
    ):
        result = (
            db.query(func.count(Claim.claim_id))
            .join(
                Policy,
                Claim.policy_id == Policy.policy_id,
            )
            .filter(
                Policy.customer_id == customer_id,
            )
            .scalar()
        )

        return result or 0
