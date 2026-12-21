
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class AnomalyCreate(BaseModel):
    claim_id: int
    anomaly_type: str = Field(min_length=2, max_length=100)
    severity: str = Field(pattern="^(low|medium|high|critical)$")
    evidence: dict[str, Any]


class AnomalyResponse(BaseModel):
    anomaly_id: int
    claim_id: int
    anomaly_type: str
    severity: str
    evidence: dict[str, Any]
    detected_at: datetime | None

    model_config = ConfigDict(from_attributes=True)
