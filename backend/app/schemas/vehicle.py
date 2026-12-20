
from pydantic import BaseModel, ConfigDict, Field


# Schema for creating a vehicle
class VehicleCreate(BaseModel):
    registration_number: str = Field(
        min_length=5,
        max_length=20
    )

    model: str = Field(
        min_length=2,
        max_length=100
    )


# Schema for returning vehicle details
class VehicleResponse(BaseModel):
    vehicle_id: int
    user_id: int
    registration_number: str
    model: str

    model_config = ConfigDict(from_attributes=True)
