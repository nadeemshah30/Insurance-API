from datetime import date

from sqlalchemy import asc, desc
from sqlalchemy.orm import Session

from app.models.claim import Claim
from app.models.customer import Customer
from app.models.policy import Policy


class ClaimRepository:

    # ---------------------------------------------------------
    # INSERT CLAIMS
    # ---------------------------------------------------------

    @staticmethod
    def insert_claims(
        db: Session,
        dataframe,
    ):
        inserted = 0
        for _, row in dataframe.iterrows():
            existing = db.query(Claim).filter(Claim.claim_id == row["claim_id"]).first()

            if existing:
                continue

            claim = Claim(
                claim_id=row["claim_id"],
                policy_id=row["policy_id"],
                loss_date=row["loss_date"],
                loss_amount=float(row["loss_amount"]),
                cause=row["cause"],
            )

            db.merge(claim)

            inserted += 1

        db.commit()

        return inserted

    # ---------------------------------------------------------
    # GET SINGLE CLAIM
    # ---------------------------------------------------------

    @staticmethod
    def get_claim_details(
        db: Session,
        claim_id: str,
    ):

        return (
            db.query(
                Claim,
                Policy,
                Customer,
            )
            .join(
                Policy,
                Claim.policy_id == Policy.policy_id,
            )
            .join(
                Customer,
                Policy.customer_id == Customer.customer_id,
            )
            .filter(
                Claim.claim_id == claim_id,
            )
            .first()
        )

    # ---------------------------------------------------------
    # TOTAL CLAIMS OF CUSTOMER
    # ---------------------------------------------------------

    @staticmethod
    def get_customer_claim_count(
        db: Session,
        customer_id: str,
    ):

        return (
            db.query(Claim)
            .join(
                Policy,
                Claim.policy_id == Policy.policy_id,
            )
            .filter(
                Policy.customer_id == customer_id,
            )
            .count()
        )

    # ---------------------------------------------------------
    # SEARCH CLAIMS
    # ---------------------------------------------------------

    @staticmethod
    def search_claims(
        db: Session,
        city: str | None = None,
        state: str | None = None,
        cause: str | None = None,
        start_date: date | None = None,
        end_date: date | None = None,
        sort_by: str = "loss_date",
        order: str = "asc",
    ):
        query = (
            db.query(
                Claim,
                Policy,
                Customer,
            )
            .join(
                Policy,
                Claim.policy_id == Policy.policy_id,
            )
            .join(
                Customer,
                Policy.customer_id == Customer.customer_id,
            )
        )

        # -----------------------------
        # FILTER CITY
        # -----------------------------

        if city:
            query = query.filter(Customer.city.ilike(f"%{city}%"))

        # -----------------------------
        # FILTER STATE
        # -----------------------------

        if state:
            query = query.filter(Customer.state.ilike(f"%{state}%"))

        # -----------------------------
        # FILTER CAUSE
        # -----------------------------

        if cause:
            query = query.filter(Claim.cause.ilike(f"%{cause}%"))

        # -----------------------------
        # DATE RANGE
        # -----------------------------

        if start_date:
            query = query.filter(Claim.loss_date >= start_date)

        if end_date:
            query = query.filter(Claim.loss_date <= end_date)

        # -----------------------------
        # SORTING
        # -----------------------------

        sort_columns = {
            "loss_date": Claim.loss_date,
            "loss_amount": Claim.loss_amount,
            "cause": Claim.cause,
            "customer": Customer.name,
            "city": Customer.city,
            "state": Customer.state,
        }

        sort_column = sort_columns.get(
            sort_by,
            Claim.loss_date,
        )

        if order.lower() == "desc":
            query = query.order_by(desc(sort_column))

        else:
            query = query.order_by(asc(sort_column))

        return query.all()
