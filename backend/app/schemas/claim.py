
from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


# Schema for submitting an insurance claim
class ClaimCreate(BaseModel):
    vehicle_id: int
    policy_id: int
    accident_date: date
    accident_location: str = Field(min_length=2, max_length=200)
    claim_amount: float = Field(gt=0)
    description: str = Field(min_length=10, max_length=2000)


# Schema for claim response
class ClaimResponse(BaseModel):
    claim_id: int
    user_id: int
    vehicle_id: int
    policy_id: int
    accident_date: date
    accident_location: str
    claim_amount: float
    description: str
    status: str

    model_config = ConfigDict(from_attributes=True)
