
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.dependencies import get_current_user, require_role
from backend.app.models.claim import Claim
from backend.app.models.anomaly_result import AnomalyResult
from backend.app.models.user import User
from backend.app.schemas.anomaly import (
    AnomalyCreate,
    AnomalyResponse,
)

router = APIRouter(
    prefix="/api/anomalies",
    tags=["Anomalies"]
)


@router.post(
    "/",
    response_model=AnomalyResponse,
    status_code=201
)
def create_anomaly(
    data: AnomalyCreate,
    db: Session = Depends(get_db),
    reviewer: User = Depends(require_role("reviewer"))
):
    claim = db.query(Claim).filter(
        Claim.claim_id == data.claim_id
    ).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    anomaly = AnomalyResult(
        claim_id=data.claim_id,
        anomaly_type=data.anomaly_type,
        severity=data.severity,
        evidence=data.evidence
    )

    db.add(anomaly)
    db.commit()
    db.refresh(anomaly)

    return anomaly


@router.get(
    "/claim/{claim_id}",
    response_model=list[AnomalyResponse]
)
def get_anomalies(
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

    return db.query(AnomalyResult).filter(
        AnomalyResult.claim_id == claim_id
    ).all()
