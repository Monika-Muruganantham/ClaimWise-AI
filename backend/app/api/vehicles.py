
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.dependencies import get_current_user
from backend.app.models.user import User
from backend.app.models.vehicle import Vehicle
from backend.app.schemas.vehicle import VehicleCreate, VehicleResponse


router = APIRouter(
    prefix="/api/vehicles",
    tags=["Vehicles"]
)


# Register a new vehicle
@router.post(
    "/",
    response_model=VehicleResponse,
    status_code=status.HTTP_201_CREATED
)
def create_vehicle(
    vehicle_data: VehicleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    existing_vehicle = db.query(Vehicle).filter(
        Vehicle.registration_number == vehicle_data.registration_number
    ).first()

    if existing_vehicle:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Vehicle is already registered"
        )

    new_vehicle = Vehicle(
        user_id=current_user.user_id,
        registration_number=vehicle_data.registration_number,
        model=vehicle_data.model
    )

    db.add(new_vehicle)
    db.commit()
    db.refresh(new_vehicle)

    return new_vehicle


# Get vehicles belonging to the logged-in customer
@router.get(
    "/",
    response_model=list[VehicleResponse]
)
def get_my_vehicles(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    vehicles = db.query(Vehicle).filter(
        Vehicle.user_id == current_user.user_id
    ).all()

    return vehicles
