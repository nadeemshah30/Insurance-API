from pydantic import BaseModel

# ==========================================================
# STATE REPORT
# ==========================================================


class StateReportResponse(BaseModel):
    state: str
    total_claims: int
    average_payout: float
    maximum_payout: float
    total_payout: float


# ==========================================================
# TOP CITY REPORT
# ==========================================================


class CityReportResponse(BaseModel):
    city: str
    total_claims: int
    total_payout: float


# ==========================================================
# CLAIM CAUSE REPORT
# ==========================================================


class CauseReportResponse(BaseModel):
    cause: str
    total_claims: int
    average_payout: float
    maximum_payout: float
    total_payout: float
