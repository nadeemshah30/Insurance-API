from fastapi import UploadFile, status
from sqlalchemy.orm import Session

from app.core.logger import logger
from app.models.claim import Claim
from app.models.customer import Customer
from app.models.policy import Policy
from app.repositories.claim_repository import ClaimRepository
from app.repositories.customer_repository import CustomerRepository
from app.repositories.policy_repository import PolicyRepository
from app.services.csv_service import CSVService
from app.validators.business_validator import BusinessValidator


class UploadService:

    @staticmethod
    async def upload_csv_data(
        db: Session,
        customer_file: UploadFile,
        policy_file: UploadFile,
        claim_file: UploadFile,
    ):

        logger.info("Upload Started")

        # =====================================================
        # READ CSV FILES
        # =====================================================

        customer_df = await CSVService.read_csv(customer_file)
        policy_df = await CSVService.read_csv(policy_file)
        claim_df = await CSVService.read_csv(claim_file)

        # =====================================================
        # CLEAN DATA
        # =====================================================

        customer_df, customer_invalid = CSVService.clean_dataframe(
            customer_df,
            required_columns=[
                "customer_id",
                "name",
                "age",
                "city",
                "state",
            ],
            numeric_columns=[
                "age",
            ],
        )

        policy_df, policy_invalid = CSVService.clean_dataframe(
            policy_df,
            required_columns=[
                "policy_id",
                "customer_id",
                "policy_issue_date",
                "coverage_limit",
                "deductible",
                "state",
            ],
            numeric_columns=[
                "coverage_limit",
                "deductible",
            ],
            date_columns=[
                "policy_issue_date",
            ],
        )

        claim_df, claim_invalid = CSVService.clean_dataframe(
            claim_df,
            required_columns=[
                "claim_id",
                "policy_id",
                "loss_date",
                "loss_amount",
                "cause",
            ],
            numeric_columns=[
                "loss_amount",
            ],
            date_columns=[
                "loss_date",
            ],
        )

        # =====================================================
        # FETCH EXISTING DATABASE IDs
        # =====================================================

        existing_customer_ids = {row[0] for row in db.query(Customer.customer_id).all()}

        existing_policy_ids = {row[0] for row in db.query(Policy.policy_id).all()}

        existing_claim_ids = {row[0] for row in db.query(Claim.claim_id).all()}

        # =====================================================
        # BUSINESS VALIDATION
        # =====================================================

        customer_df, customer_errors = BusinessValidator.validate_customers(
            customer_df,
            existing_customer_ids,
        )

        customer_ids = set(customer_df["customer_id"]) | existing_customer_ids

        policy_df, policy_errors = BusinessValidator.validate_policies(
            policy_df,
            customer_ids,
            existing_policy_ids,
        )

        claim_df, claim_errors = BusinessValidator.validate_claims(
            claim_df,
            policy_df,
            existing_claim_ids,
        )

        # =====================================================
        # DATABASE INSERT
        # =====================================================

        customer_count = 0
        policy_count = 0
        claim_count = 0

        try:
            customer_count = CustomerRepository.insert_customers(
                db,
                customer_df,
            )

            policy_count = PolicyRepository.insert_policies(
                db,
                policy_df,
            )

            claim_count = ClaimRepository.insert_claims(
                db,
                claim_df,
            )

            db.commit()

            logger.info("Database transaction committed successfully.")

        except Exception as exception:
            db.rollback()
            logger.exception(f"Upload failed : {exception}")
            raise

        # =====================================================
        # BUILD ERROR LIST
        # =====================================================

        errors = []

        errors.extend(["Invalid customer record" for _ in customer_invalid.index])

        errors.extend(["Invalid policy record" for _ in policy_invalid.index])

        errors.extend(["Invalid claim record" for _ in claim_invalid.index])

        for item in customer_errors:
            errors.extend(item["errors"])

        for item in policy_errors:
            errors.extend(item["errors"])

        for item in claim_errors:
            errors.extend(item["errors"])

        # =====================================================
        # LOG SUMMARY
        # =====================================================

        logger.info(f"Inserted Customers : {customer_count}")

        logger.info(f"Inserted Policies : {policy_count}")

        logger.info(f"Inserted Claims : {claim_count}")

        logger.info(f"Rejected Records : {len(errors)}")

        logger.info("Upload Completed")

        # =====================================================
        # RESPONSE
        # =====================================================

        total_records = (
            len(customer_df)
            + len(policy_df)
            + len(claim_df)
            + len(customer_invalid)
            + len(policy_invalid)
            + len(claim_invalid)
        )

        inserted = customer_count + policy_count + claim_count

        response = {

            "total_records": total_records,

            "inserted": inserted,

            "rejected": len(errors),

            "errors": errors,

        }

        if inserted == 0:
            response["status_code"] = status.HTTP_409_CONFLICT
        else:
            response["status_code"] = status.HTTP_201_CREATED

        return response

        # return {
        #     "total_records": total_records,
        #     "inserted": (customer_count + policy_count + claim_count),
        #     "rejected": len(errors),
        #     "errors": errors,
        # }
