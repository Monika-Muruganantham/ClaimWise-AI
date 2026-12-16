
from pydantic import BaseModel, ConfigDict, Field


# Schema for user registration
class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str
    password: str = Field(min_length=8, max_length=128)


# Schema for user login
class UserLogin(BaseModel):
    email: str
    password: str


# Schema for user response
class UserResponse(BaseModel):
    user_id: int
    name: str
    email: str
    role: str

    model_config = ConfigDict(from_attributes=True)
