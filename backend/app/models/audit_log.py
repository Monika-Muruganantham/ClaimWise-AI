
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.app.database import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    log_id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=True)
    claim_id = Column(Integer, ForeignKey("claims.claim_id"), nullable=True)

    event = Column(String(255), nullable=False)

    timestamp = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User")
    claim = relationship("Claim")
