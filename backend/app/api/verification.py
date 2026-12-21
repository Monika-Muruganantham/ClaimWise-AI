
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.dependencies import get_current_user, require_role
from backend.app.models.claim import Claim
from backend.app.models.verification_result import VerificationResult
from backend.app.models.user import User
from backend.app.schemas.verification import (
    VerificationCreate,
    VerificationResponse,
)

router = APIRouter(
    prefix="/api/verification",
    tags=["Verification"]
)


@router.post(
    "/",
    response_model=VerificationResponse,
    status_code=201
)
def create_verification(
    data: VerificationCreate,
    db: Session = Depends(get_db),
    reviewer: User = Depends(require_role("reviewer"))
):
    claim = db.query(Claim).filter(
        Claim.claim_id == data.claim_id
    ).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    result = VerificationResult(
        claim_id=data.claim_id,
        check_type=data.check_type,
        result=data.result,
        explanation=data.explanation
    )

    db.add(result)
    db.commit()
    db.refresh(result)

    return result


@router.get(
    "/claim/{claim_id}",
    response_model=list[VerificationResponse]
)
def get_verification_results(
    claim_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    claim = db.query(Claim).filter(
        Claim.claim_id == claim_id,
        Claim.user_id == current_user.user_id
    ).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    return db.query(VerificationResult).filter(
        VerificationResult.claim_id == claim_id
    ).all()
