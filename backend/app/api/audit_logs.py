
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.dependencies import require_role
from backend.app.models.user import User
from backend.app.models.claim import Claim
from backend.app.models.audit_log import AuditLog
from backend.app.schemas.audit_log import AuditLogResponse

router = APIRouter(
    prefix="/api/audit-logs",
    tags=["Audit Logs"]
)


@router.get(
    "/claim/{claim_id}",
    response_model=list[AuditLogResponse]
)
def get_claim_audit_logs(
    claim_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("reviewer"))
):
    claim = db.query(Claim).filter(
        Claim.claim_id == claim_id
    ).first()

    if not claim:
        raise HTTPException(
            status_code=404,
            detail="Claim not found"
        )

    logs = db.query(AuditLog).filter(
        AuditLog.claim_id == claim_id
    ).order_by(
        AuditLog.timestamp.desc()
    ).all()

    return logs
