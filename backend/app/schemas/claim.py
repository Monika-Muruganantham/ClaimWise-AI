
from datetime import date
from pydantic import BaseModel, ConfigDict, Field


class ClaimCreate(BaseModel):
    vehicle_id: int
    policy_id: int
    accident_date: date
    accident_location: str = Field(min_length=3, max_length=200)
    claim_amount: float = Field(gt=0)
    description: str | None = None


class ClaimResponse(BaseModel):
    claim_id: int
    user_id: int
    vehicle_id: int
    policy_id: int
    accident_date: date
    accident_location: str
    claim_amount: float
    description: str | None
    status: str

    model_config = ConfigDict(from_attributes=True)
