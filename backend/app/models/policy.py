
from sqlalchemy import Column, Integer, String, Date, ForeignKey, Float
from sqlalchemy.orm import relationship

from backend.app.database import Base


class Policy(Base):
    __tablename__ = "policies"

    policy_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    vehicle_id = Column(
        Integer, ForeignKey("vehicles.vehicle_id"), nullable=False
    )

    policy_number = Column(String(50), unique=True, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    coverage_type = Column(String(50), nullable=False)
    insured_value = Column(Float, nullable=False)

    owner = relationship("User", back_populates="policies")
    vehicle = relationship("Vehicle", back_populates="policies")
    claims = relationship("Claim", back_populates="policy")
