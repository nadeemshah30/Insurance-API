from typing import List

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.customer_schema import (
    TopCustomerResponse,
)
from app.services.customer_service import (
    CustomerService,
)

router = APIRouter(
    prefix="/customers",
    tags=["Customers"],
)


@router.get(
    "/top",
    response_model=List[TopCustomerResponse],
    summary="Top Customers",
)
def get_top_customers(
    n: int = Query(
        default=10,
        ge=1,
        le=100,
    ),
    db: Session = Depends(get_db),
):

    return CustomerService.get_top_customers(
        db=db,
        n=n,
    )
