
from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.app.database import Base


class ReviewerAction(Base):
    __tablename__ = "reviewer_actions"

    action_id = Column(Integer, primary_key=True, index=True)

    claim_id = Column(
        Integer,
        ForeignKey("claims.claim_id"),
        nullable=False
    )

    reviewer_id = Column(
        Integer,
        ForeignKey("users.user_id"),
        nullable=False
    )

    action = Column(String(50), nullable=False)
    notes = Column(Text, nullable=True)

    timestamp = Column(DateTime(timezone=True), server_default=func.now())

    claim = relationship("Claim", back_populates="reviewer_actions")
    reviewer = relationship("User")
