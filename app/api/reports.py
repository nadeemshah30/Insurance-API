from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.report_schema import (
    CauseReportResponse,
    CityReportResponse,
    StateReportResponse,
)
from app.services.report_service import (
    ReportService,
)

router = APIRouter(
    prefix="/reports",
    tags=["Reports"],
)


# ==========================================================
# STATE REPORT
# ==========================================================


@router.get(
    "/state",
    response_model=List[StateReportResponse],
    summary="State Report",
    description="""
    Returns:

    - Total Claims
    - Average Payout
    - Maximum Payout
    - Total Payout

    Grouped by State.
    """,
)
def state_report(
    db: Session = Depends(get_db),
):

    return ReportService.get_state_report(db)


# ==========================================================
# TOP CITIES REPORT
# ==========================================================


@router.get(
    "/cities",
    response_model=List[CityReportResponse],
    summary="Top Cities Report",
    description="""
    Returns total payout grouped by city.
    """,
)
def city_report(
    db: Session = Depends(get_db),
):

    return ReportService.get_top_cities(db)


# ==========================================================
# CAUSE REPORT
# ==========================================================


@router.get(
    "/causes",
    response_model=List[CauseReportResponse],
    summary="Cause Report",
    description="""
    Returns payout report grouped by claim cause.
    """,
)
def cause_report(
    db: Session = Depends(get_db),
):

    return ReportService.get_cause_report(db)
