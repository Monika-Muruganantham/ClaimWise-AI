
from sqlalchemy import Column, Integer, ForeignKey, JSON, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.app.database import Base


class ExtractedData(Base):
    __tablename__ = "extracted_data"

    extraction_id = Column(Integer, primary_key=True, index=True)
    document_id = Column(
        Integer,
        ForeignKey("documents.document_id"),
        nullable=False
    )

    extracted_fields = Column(JSON, nullable=False)
    confidence = Column(JSON, nullable=True)
    source_references = Column(JSON, nullable=True)

    extracted_at = Column(DateTime(timezone=True), server_default=func.now())

    document = relationship("Document", back_populates="extracted_data")
