
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.dependencies import require_role
from backend.app.models.user import User
from backend.app.models.claim import Claim
from backend.app.models.reviewer_action import ReviewerAction
from backend.app.schemas.reviewer_action import (
    ReviewerActionCreate,
    ReviewerActionResponse
)


router = APIRouter(
    prefix="/api/reviewer-actions",
    tags=["Reviewer Actions"]
)


# Record a reviewer's decision
@router.post(
    "/",
    response_model=ReviewerActionResponse,
    status_code=status.HTTP_201_CREATED
)
def create_reviewer_action(
    action_data: ReviewerActionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("reviewer"))
):
    claim = db.query(Claim).filter(
        Claim.claim_id == action_data.claim_id
    ).first()

    if not claim:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Claim not found"
        )

    new_action = ReviewerAction(
        claim_id=action_data.claim_id,
        reviewer_id=current_user.user_id,
        action=action_data.action,
        notes=action_data.notes
    )

    db.add(new_action)
    db.commit()
    db.refresh(new_action)

    return new_action


# Retrieve review history for a claim
@router.get(
    "/claim/{claim_id}",
    response_model=list[ReviewerActionResponse]
)
def get_reviewer_actions(
    claim_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("reviewer"))
):
    claim = db.query(Claim).filter(
        Claim.claim_id == claim_id
    ).first()

    if not claim:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Claim not found"
        )

    return db.query(ReviewerAction).filter(
        ReviewerAction.claim_id == claim_id
    ).order_by(ReviewerAction.timestamp.desc()).all()
