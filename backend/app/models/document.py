
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.app.database import Base


class Document(Base):
    __tablename__ = "documents"

    document_id = Column(Integer, primary_key=True, index=True)
    claim_id = Column(Integer, ForeignKey("claims.claim_id"), nullable=False)

    file_name = Column(String(255), nullable=False)
    document_type = Column(String(50), nullable=False)
    file_hash = Column(String(64), nullable=True, index=True)
    file_path = Column(String(500), nullable=False)

    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())

    claim = relationship("Claim", back_populates="documents")
    extracted_data = relationship(
    "ExtractedData",
    back_populates="document",
    cascade="all, delete-orphan"
)
