
from datetime import date

from pydantic import BaseModel, ConfigDict, Field


# Schema for creating an insurance policy
class PolicyCreate(BaseModel):
    vehicle_id: int
    policy_number: str = Field(min_length=3, max_length=50)
    start_date: date
    end_date: date
    coverage_type: str
    insured_value: float = Field(gt=0)


# Schema for policy response
class PolicyResponse(BaseModel):
    policy_id: int
    user_id: int
    vehicle_id: int
    policy_number: str
    start_date: date
    end_date: date
    coverage_type: str
    insured_value: float

    model_config = ConfigDict(from_attributes=True)
