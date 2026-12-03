from pydantic import BaseModel, ConfigDict

# ==========================================================
# CUSTOMER
# ==========================================================


class CustomerSchema(BaseModel):

    customer_id: str
    name: str
    age: int
    city: str
    state: str

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# POLICY
# ==========================================================


class PolicySchema(BaseModel):

    policy_id: str
    policy_issue_date: str
    coverage_limit: float
    deductible: float
    state: str

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# CLAIM
# ==========================================================


class ClaimSchema(BaseModel):

    claim_id: str
    loss_date: str
    loss_amount: float
    cause: str

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# CLAIM DETAILS RESPONSE
# Used in:
# GET /claims/{claim_id}
# ==========================================================


class ClaimDetailsResponse(BaseModel):
    customer: CustomerSchema
    policy: PolicySchema
    claim: ClaimSchema
    payout: float
    fraud_status: str


# ==========================================================
# SEARCH RESPONSE
# Used in:
# GET /claims
# ==========================================================


class SearchClaimCustomer(BaseModel):
    customer_id: str
    name: str
    city: str
    state: str


class SearchClaimPolicy(BaseModel):
    policy_id: str
    coverage_limit: float


class SearchClaimInfo(BaseModel):
    claim_id: str
    loss_date: str
    loss_amount: float
    cause: str


class SearchClaimResponse(BaseModel):
    customer: SearchClaimCustomer
    policy: SearchClaimPolicy
    claim: SearchClaimInfo
    payout: float
    fraud_status: str
