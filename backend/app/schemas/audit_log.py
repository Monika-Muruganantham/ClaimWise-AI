
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AuditLogResponse(BaseModel):
    log_id: int
    user_id: int | None
    claim_id: int | None
    event: str
    timestamp: datetime | None

    model_config = ConfigDict(from_attributes=True)
