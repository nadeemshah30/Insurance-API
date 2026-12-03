from io import BytesIO

import pandas as pd
from fastapi import UploadFile

from app.core.logger import logger
from app.validators.csv_validator import CSVValidator


class CSVService:
    """
    Service responsible for reading and cleaning uploaded CSV files.
    """

    @staticmethod
    async def read_csv(upload_file: UploadFile) -> pd.DataFrame:
        """
        Read uploaded CSV file into DataFrame.
        """

        logger.info(f"Reading uploaded file: {upload_file.filename}")

        contents = await upload_file.read()

        dataframe = pd.read_csv(BytesIO(contents))

        logger.info(
            f"{upload_file.filename} loaded successfully "
            f"with {len(dataframe)} rows."
        )

        return dataframe

    @staticmethod
    def clean_dataframe(
        dataframe: pd.DataFrame,
        required_columns: list[str],
        numeric_columns: list[str] | None = None,
        date_columns: list[str] | None = None,
    ):

        numeric_columns = numeric_columns or []
        date_columns = date_columns or []

        dataframe = CSVValidator.standardize_columns(dataframe)

        CSVValidator.validate_columns(
            dataframe,
            required_columns,
        )

        dataframe = CSVValidator.remove_duplicates(dataframe)

        dataframe = CSVValidator.trim_whitespace(dataframe)

        dataframe = CSVValidator.replace_empty_with_null(dataframe)

        if numeric_columns:

            dataframe = CSVValidator.convert_numeric(
                dataframe,
                numeric_columns,
            )

        if date_columns:

            dataframe = CSVValidator.convert_dates(
                dataframe,
                date_columns,
            )

        valid_rows, invalid_rows = CSVValidator.separate_invalid_rows(
            dataframe,
            required_columns,
        )

        return valid_rows, invalid_rows
