
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class DocumentResponse(BaseModel):
    document_id: int
    claim_id: int
    file_name: str
    document_type: str
    file_hash: str | None
    file_path: str
    uploaded_at: datetime | None

    model_config = ConfigDict(from_attributes=True)
