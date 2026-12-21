
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class ReviewerActionCreate(BaseModel):
    claim_id: int
    action: str = Field(
        pattern="^(approved|rejected|needs_more_information)$"
    )
    notes: str | None = None


class ReviewerActionResponse(BaseModel):
    action_id: int
    claim_id: int
    reviewer_id: int
    action: str
    notes: str | None
    timestamp: datetime | None

    model_config = ConfigDict(from_attributes=True)
