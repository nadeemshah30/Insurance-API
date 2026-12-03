import pandas as pd

from app.core.logger import logger


class CSVValidator:

    @staticmethod
    def standardize_columns(
        dataframe: pd.DataFrame,
    ):

        dataframe.columns = dataframe.columns.str.strip().str.lower()

        logger.info("Column names standardized.")

        return dataframe

    @staticmethod
    def validate_columns(
        dataframe,
        required_columns,
    ):

        missing = [
            column for column in required_columns if column not in dataframe.columns
        ]

        if missing:

            raise ValueError(f"Missing columns: {missing}")

    @staticmethod
    def remove_duplicates(
        dataframe,
    ):

        before = len(dataframe)

        dataframe = dataframe.drop_duplicates()

        logger.info(f"Removed {before-len(dataframe)} duplicate rows.")

        return dataframe

    @staticmethod
    def trim_whitespace(
        dataframe,
    ):

        for column in dataframe.select_dtypes(include="object"):
            dataframe[column] = dataframe[column].str.strip()

        return dataframe

    @staticmethod
    def replace_empty_with_null(
        dataframe,
    ):

        dataframe.replace(
            r"^\s*$",
            pd.NA,
            regex=True,
        )

        return dataframe

    @staticmethod
    def convert_numeric(
        dataframe,
        columns,
    ):

        for column in columns:

            dataframe[column] = pd.to_numeric(
                dataframe[column],
                errors="coerce",
            )

        return dataframe

    @staticmethod
    def convert_dates(
        dataframe,
        columns,
    ):

        for column in columns:

            dataframe[column] = pd.to_datetime(
                dataframe[column],
                errors="coerce",
            )

        return dataframe

    @staticmethod
    def separate_invalid_rows(
        dataframe,
        required_columns,
    ):
        invalid = dataframe[dataframe[required_columns].isna().any(axis=1)]

        valid = dataframe.drop(invalid.index)

        return valid, invalid
