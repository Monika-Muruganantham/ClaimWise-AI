
from datetime import datetime

from pydantic import BaseModel, ConfigDict


# Schema for document response
class DocumentResponse(BaseModel):
    document_id: int
    claim_id: int
    file_name: str
    document_type: str
    uploaded_at: datetime

    model_config = ConfigDict(from_attributes=True)
