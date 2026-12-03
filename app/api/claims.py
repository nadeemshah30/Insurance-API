from datetime import date
from typing import List

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.claim_schema import (
    ClaimDetailsResponse,
    SearchClaimResponse,
)
from app.services.claim_service import ClaimService

router = APIRouter(
    prefix="/claims",
    tags=["Claims"],
)


# ==========================================================
# GET CLAIM DETAILS
# ==========================================================


@router.get(
    "/{claim_id}",
    response_model=ClaimDetailsResponse,
    summary="Get Claim Details",
    description="Returns claim details along with customer, policy, calculated payout and fraud status.",
)
def get_claim_details(
    claim_id: str,
    db: Session = Depends(get_db),
):

    return ClaimService.get_claim(
        db=db,
        claim_id=claim_id,
    )


# ==========================================================
# SEARCH CLAIMS
# ==========================================================


@router.get(
    "",
    response_model=List[SearchClaimResponse],
    summary="Search Claims",
    description="Search claims using filters such as city, state, cause, payout, date range and sorting.",
)
def search_claims(
    city: str | None = Query(default=None, description="Filter by customer city"),
    state: str | None = Query(default=None, description="Filter by customer state"),
    cause: str | None = Query(default=None, description="Filter by claim cause"),
    start_date: date | None = Query(
        default=None, description="Loss date greater than or equal to"
    ),
    end_date: date | None = Query(
        default=None, description="Loss date less than or equal to"
    ),
    min_payout: float | None = Query(default=None, ge=0, description="Minimum payout"),
    max_payout: float | None = Query(default=None, ge=0, description="Maximum payout"),
    sort_by: str = Query(
        default="loss_date",
        description="""
            Available values:

            - loss_date
            - loss_amount
            - cause
            - customer
            - city
            - state
            """,
    ),
    order: str = Query(
        default="asc", pattern="^(asc|desc)$", description="Sorting order"
    ),
    db: Session = Depends(get_db),
):

    return ClaimService.search_claims(
        db=db,
        city=city,
        state=state,
        cause=cause,
        start_date=start_date,
        end_date=end_date,
        min_payout=min_payout,
        max_payout=max_payout,
        sort_by=sort_by,
        order=order,
    )
