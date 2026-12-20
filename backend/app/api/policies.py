
from datetime import date

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.dependencies import get_current_user
from backend.app.models.user import User
from backend.app.models.vehicle import Vehicle
from backend.app.models.policy import Policy
from backend.app.schemas.policy import PolicyCreate, PolicyResponse


router = APIRouter(prefix="/api/policies", tags=["Policies"])


# Register a new insurance policy
@router.post(
    "/",
    response_model=PolicyResponse,
    status_code=status.HTTP_201_CREATED
)
def create_policy(
    policy_data: PolicyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Check whether the vehicle belongs to the logged-in customer
    vehicle = db.query(Vehicle).filter(
        Vehicle.vehicle_id == policy_data.vehicle_id,
        Vehicle.user_id == current_user.user_id
    ).first()

    if not vehicle:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found or does not belong to you"
        )

    # Validate policy dates
    if policy_data.end_date <= policy_data.start_date:
        raise HTTPException(
            status_code=400,
            detail="Policy end date must be after start date"
        )

    # Check duplicate policy number
    existing_policy = db.query(Policy).filter(
        Policy.policy_number == policy_data.policy_number
    ).first()

    if existing_policy:
        raise HTTPException(
            status_code=409,
            detail="Policy number already exists"
        )

    new_policy = Policy(
        user_id=current_user.user_id,
        vehicle_id=policy_data.vehicle_id,
        policy_number=policy_data.policy_number,
        start_date=policy_data.start_date,
        end_date=policy_data.end_date,
        coverage_type=policy_data.coverage_type,
        insured_value=policy_data.insured_value
    )

    db.add(new_policy)
    db.commit()
    db.refresh(new_policy)

    return new_policy


# Get all policies belonging to the logged-in customer
@router.get("/", response_model=list[PolicyResponse])
def get_my_policies(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Policy).filter(
        Policy.user_id == current_user.user_id
    ).all()


# Get a specific policy
@router.get("/{policy_id}", response_model=PolicyResponse)
def get_policy(
    policy_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    policy = db.query(Policy).filter(
        Policy.policy_id == policy_id,
        Policy.user_id == current_user.user_id
    ).first()

    if not policy:
        raise HTTPException(
            status_code=404,
            detail="Policy not found"
        )

    return policy
