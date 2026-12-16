from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from backend.app.database import Base


class Vehicle(Base):
    __tablename__ = "vehicles"

    vehicle_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)

    registration_number = Column(
        String(20), unique=True, index=True, nullable=False
    )
    model = Column(String(100), nullable=False)

    owner = relationship("User", back_populates="vehicles")
    policies = relationship("Policy", back_populates="vehicle")
    claims = relationship("Claim", back_populates="vehicle")