from pydantic import BaseModel


class UploadSummary(BaseModel):
    total_records: int
    inserted: int
    rejected: int
    errors: list[str]
