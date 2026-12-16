from sqlalchemy import Column, Integer, String
from backend.app.database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default="customer")
    vehicles = relationship("Vehicle", back_populates="owner")
    policies = relationship("Policy", back_populates="owner")
    claims = relationship("Claim", back_populates="owner")