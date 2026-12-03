# from fastapi import APIRouter, Depends, File, UploadFile
# from sqlalchemy.orm import Session

# from app.database.session import get_db
# from app.schemas.upload_schema import UploadSummary
# from app.services.upload_service import UploadService

# router = APIRouter(
#     prefix="/upload",
#     tags=["Upload"],
# )


# @router.post(
#     "",
#     response_model=UploadSummary,
#     status_code=201,
#     summary="Upload customer, policy and claim CSV files",
# )
# async def upload_files(
#     customer_file: UploadFile = File(...),
#     policy_file: UploadFile = File(...),
#     claim_file: UploadFile = File(...),
#     db: Session = Depends(get_db),
# ):

#     return await UploadService.upload_csv_data(
#         db=db,
#         customer_file=customer_file,
#         policy_file=policy_file,
#         claim_file=claim_file,
#     )



from fastapi import (
    APIRouter,
    Depends,
    File,
    Response,
    UploadFile,
    status,
)
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.upload_schema import UploadSummary
from app.services.upload_service import UploadService

router = APIRouter(
    prefix="/upload",
    tags=["Upload"],
)


@router.post(
    "",
    response_model=UploadSummary,
    summary="Upload customer, policy and claim CSV files",
    description="""
Upload customer.csv, policy.csv and claims.csv.

### Processing
- Validate required columns
- Validate data types
- Remove duplicate records
- Trim whitespace
- Handle NULL values
- Parse dates
- Validate relationships
- Apply business rules
- Store only valid records
- Reject invalid records

### Possible Responses
- **201** : Records uploaded successfully.
- **409** : Records already exist in the database.
- **400** : Invalid CSV or missing columns.
""",
)
async def upload_files(
    response: Response,
    customer_file: UploadFile = File(...),
    policy_file: UploadFile = File(...),
    claim_file: UploadFile = File(...),
    db: Session = Depends(get_db),
):

    result = await UploadService.upload_csv_data(
        db=db,
        customer_file=customer_file,
        policy_file=policy_file,
        claim_file=claim_file,
    )

    response.status_code = result.pop(
        "status_code",
        status.HTTP_201_CREATED,
    )

    return result