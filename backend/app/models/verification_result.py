
from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.app.database import Base


class VerificationResult(Base):
    __tablename__ = "verification_results"

    result_id = Column(Integer, primary_key=True, index=True)
    claim_id = Column(
        Integer,
        ForeignKey("claims.claim_id"),
        nullable=False
    )

    check_type = Column(String(100), nullable=False)
    result = Column(String(30), nullable=False)
    explanation = Column(Text, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    claim = relationship("Claim", back_populates="verification_results")
