
from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Text
from sqlalchemy.orm import relationship

from backend.app.database import Base


class Claim(Base):
    __tablename__ = "claims"

    claim_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    vehicle_id = Column(Integer, ForeignKey("vehicles.vehicle_id"), nullable=False)
    policy_id = Column(Integer, ForeignKey("policies.policy_id"), nullable=False)

    accident_date = Column(Date, nullable=False)
    accident_location = Column(String(200), nullable=False)
    claim_amount = Column(Float, nullable=False)
    description = Column(Text, nullable=True)

    status = Column(String(30), default="submitted", nullable=False)

    owner = relationship("User", back_populates="claims")
    vehicle = relationship("Vehicle", back_populates="claims")
    policy = relationship("Policy", back_populates="claims")
    documents = relationship("Document", back_populates="claim")
    verification_results = relationship(
    "VerificationResult",
    back_populates="claim",
    cascade="all, delete-orphan"
)
    anomaly_results = relationship(
    "AnomalyResult",
    back_populates="claim",
    cascade="all, delete-orphan"
)
    reviewer_actions = relationship(
    "ReviewerAction",
    back_populates="claim",
    cascade="all, delete-orphan"
)