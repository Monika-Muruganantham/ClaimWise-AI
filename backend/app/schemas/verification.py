
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class VerificationCreate(BaseModel):
    claim_id: int
    check_type: str = Field(min_length=2, max_length=100)
    result: str = Field(pattern="^(passed|failed|needs_review)$")
    explanation: str = Field(min_length=5)


class VerificationResponse(BaseModel):
    result_id: int
    claim_id: int
    check_type: str
    result: str
    explanation: str
    created_at: datetime | None

    model_config = ConfigDict(from_attributes=True)
