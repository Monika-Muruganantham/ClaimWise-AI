
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.dependencies import get_current_user
from backend.app.models.user import User
from backend.app.models.vehicle import Vehicle
from backend.app.models.policy import Policy
from backend.app.models.claim import Claim
from backend.app.schemas.claim import ClaimCreate, ClaimResponse


router = APIRouter(prefix="/api/claims", tags=["Claims"])


# Submit a new insurance claim
@router.post(
    "/",
    response_model=ClaimResponse,
    status_code=status.HTTP_201_CREATED
)
def create_claim(
    claim_data: ClaimCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Verify vehicle ownership
    vehicle = db.query(Vehicle).filter(
        Vehicle.vehicle_id == claim_data.vehicle_id,
        Vehicle.user_id == current_user.user_id
    ).first()

    if not vehicle:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found or does not belong to you"
        )

    # Verify policy ownership and vehicle association
    policy = db.query(Policy).filter(
        Policy.policy_id == claim_data.policy_id,
        Policy.user_id == current_user.user_id,
        Policy.vehicle_id == claim_data.vehicle_id
    ).first()

    if not policy:
        raise HTTPException(
            status_code=404,
            detail="Policy not found or not linked to this vehicle"
        )

    # Check accident date against policy period
    if not (policy.start_date <= claim_data.accident_date <= policy.end_date):
        raise HTTPException(
            status_code=400,
            detail="Accident date is outside the policy coverage period"
        )

    # Create claim
    new_claim = Claim(
        user_id=current_user.user_id,
        vehicle_id=claim_data.vehicle_id,
        policy_id=claim_data.policy_id,
        accident_date=claim_data.accident_date,
        accident_location=claim_data.accident_location,
        claim_amount=claim_data.claim_amount,
        description=claim_data.description,
        status="submitted"
    )

    db.add(new_claim)
    db.commit()
    db.refresh(new_claim)

    return new_claim


# Get all claims belonging to the logged-in customer
@router.get("/", response_model=list[ClaimResponse])
def get_my_claims(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Claim).filter(
        Claim.user_id == current_user.user_id
    ).all()


# Get a specific claim
@router.get("/{claim_id}", response_model=ClaimResponse)
def get_claim(
    claim_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    claim = db.query(Claim).filter(
        Claim.claim_id == claim_id,
        Claim.user_id == current_user.user_id
    ).first()

    if not claim:
        raise HTTPException(
            status_code=404,
            detail="Claim not found"
        )

    return claim
