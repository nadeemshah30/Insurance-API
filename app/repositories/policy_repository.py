from sqlalchemy.orm import Session

from app.models.policy import Policy


class PolicyRepository:

    @staticmethod
    def insert_policies(
        db: Session,
        dataframe,
    ):
        inserted = 0
        for _, row in dataframe.iterrows():

            policy = Policy(
                policy_id=row["policy_id"],
                customer_id=row["customer_id"],
                policy_issue_date=row["policy_issue_date"].date(),
                coverage_limit=float(row["coverage_limit"]),
                deductible=float(row["deductible"]),
                state=row["state"],
            )

            db.merge(policy)

            inserted += 1

        db.commit()

        return inserted
