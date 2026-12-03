from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.health_schema import (
    HealthResponse,
)
from app.services.health_service import (
    HealthService,
)

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get(
    "",
    response_model=HealthResponse,
    summary="Health Check",
    description="""
        Returns
        - API Status
        - Database Connectivity
        - Application Uptime
        """,
)
def health(
    db: Session = Depends(get_db),
):

    return HealthService.get_health(db)
