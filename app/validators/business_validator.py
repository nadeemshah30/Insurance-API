from datetime import date

import pandas as pd


class BusinessValidator:

    # ==========================================================
    # CUSTOMER VALIDATION
    # ==========================================================

    @staticmethod
    def validate_customers(
        dataframe: pd.DataFrame,
        existing_customer_ids: set = None,
    ):

        if existing_customer_ids is None:
            existing_customer_ids = set()

        valid = []
        errors = []

        uploaded_ids = set()

        for _, row in dataframe.iterrows():
            row_errors = []
            customer_id = row["customer_id"]

            # Duplicate inside uploaded CSV
            if customer_id in uploaded_ids:
                row_errors.append("Duplicate Customer ID in uploaded file.")
            else:
                uploaded_ids.add(customer_id)

            # Duplicate already in Database
            if customer_id in existing_customer_ids:
                row_errors.append("Customer ID already exists in database.")

            # Business Rule
            if row["age"] < 0:
                row_errors.append("Age cannot be negative.")

            if row_errors:
                errors.append(
                    {
                        "record": row.to_dict(),
                        "errors": row_errors,
                    }
                )

            else:
                valid.append(row.to_dict())

        valid_df = pd.DataFrame(
            valid,
            columns=dataframe.columns,
        )

        return valid_df, errors

    # ==========================================================
    # POLICY VALIDATION
    # ==========================================================

    @staticmethod
    def validate_policies(
        dataframe: pd.DataFrame,
        customer_ids: set,
        existing_policy_ids: set = None,
    ):

        if existing_policy_ids is None:
            existing_policy_ids = set()

        valid = []
        errors = []

        uploaded_policy_ids = set()

        for _, row in dataframe.iterrows():
            row_errors = []
            policy_id = row["policy_id"]

            # Duplicate inside CSV
            if policy_id in uploaded_policy_ids:
                row_errors.append("Duplicate Policy ID in uploaded file.")

            else:
                uploaded_policy_ids.add(policy_id)

            # Duplicate already in DB
            if policy_id in existing_policy_ids:
                row_errors.append("Policy ID already exists in database.")

            # Business Rules
            if row["coverage_limit"] < 0:
                row_errors.append("Coverage limit cannot be negative.")

            if row["deductible"] < 0:
                row_errors.append("Deductible cannot be negative.")

            if row["customer_id"] not in customer_ids:
                row_errors.append("Policy references non-existing customer.")

            if row_errors:
                errors.append(
                    {
                        "record": row.to_dict(),
                        "errors": row_errors,
                    }
                )

            else:
                valid.append(row.to_dict())

        valid_df = pd.DataFrame(
            valid,
            columns=dataframe.columns,
        )

        return valid_df, errors

    # ==========================================================
    # CLAIM VALIDATION
    # ==========================================================

    @staticmethod
    def validate_claims(
        dataframe: pd.DataFrame,
        policy_dataframe: pd.DataFrame,
        existing_claim_ids: set = None,
    ):

        if existing_claim_ids is None:
            existing_claim_ids = set()

        valid = []
        errors = []

        policy_map = policy_dataframe.set_index("policy_id")

        duplicate_claims = set()

        remaining_coverage = {}

        for _, policy in policy_dataframe.iterrows():
            remaining_coverage[policy["policy_id"]] = float(policy["coverage_limit"])

        for _, row in dataframe.iterrows():
            row_errors = []
            claim_id = row["claim_id"]
            policy_id = row["policy_id"]

            # -----------------------------------------
            # Duplicate inside uploaded CSV
            # -----------------------------------------

            if claim_id in duplicate_claims:
                row_errors.append("Duplicate Claim ID in uploaded file.")

            else:
                duplicate_claims.add(claim_id)

            # -----------------------------------------
            # Duplicate already in Database
            # -----------------------------------------

            if claim_id in existing_claim_ids:
                row_errors.append("Claim ID already exists in database.")

            # -----------------------------------------
            # Negative Loss
            # -----------------------------------------

            if row["loss_amount"] < 0:
                row_errors.append("Loss amount cannot be negative.")

            # -----------------------------------------
            # Future Date
            # -----------------------------------------

            if row["loss_date"].date() > date.today():
                row_errors.append("Loss date cannot be in the future.")

            # -----------------------------------------
            # Policy Validation
            # -----------------------------------------

            if policy_id not in policy_map.index:
                row_errors.append("Policy not found.")

            else:
                policy = policy_map.loc[policy_id]

                # Claim before Policy Date

                if row["loss_date"].date() < policy["policy_issue_date"].date():
                    row_errors.append(
                        "Claim date cannot be earlier than policy issue date."
                    )

                # -----------------------------------------
                # Coverage Exhausted
                # -----------------------------------------

                available = remaining_coverage[policy_id]

                approved_amount = min(
                    float(row["loss_amount"]),
                    available,
                )

                if available <= 0:
                    row_errors.append("Coverage limit exhausted. Claim rejected.")

                else:
                    remaining_coverage[policy_id] -= approved_amount

            if row_errors:
                errors.append(
                    {
                        "record": row.to_dict(),
                        "errors": row_errors,
                    }
                )

            else:
                valid.append(row.to_dict())

        valid_df = pd.DataFrame(
            valid,
            columns=dataframe.columns,
        )

        return valid_df, errors
