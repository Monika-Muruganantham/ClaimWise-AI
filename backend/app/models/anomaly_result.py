
from sqlalchemy import Column, Integer, String, ForeignKey, JSON, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.app.database import Base


class AnomalyResult(Base):
    __tablename__ = "anomaly_results"

    anomaly_id = Column(Integer, primary_key=True, index=True)
    claim_id = Column(
        Integer,
        ForeignKey("claims.claim_id"),
        nullable=False
    )

    anomaly_type = Column(String(100), nullable=False)
    severity = Column(String(30), nullable=False)
    evidence = Column(JSON, nullable=False)

    detected_at = Column(DateTime(timezone=True), server_default=func.now())

    claim = relationship("Claim", back_populates="anomaly_results")
