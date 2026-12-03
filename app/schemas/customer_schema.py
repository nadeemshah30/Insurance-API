from pydantic import BaseModel


class TopCustomerResponse(BaseModel):
    customer_id: str
    name: str
    city: str
    state: str
    total_claims: int
    total_payout: float
    fraud_status: str
