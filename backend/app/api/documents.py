
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.dependencies import get_current_user
from backend.app.models.user import User
from backend.app.models.claim import Claim
from backend.app.models.document import Document
from backend.app.schemas.document import DocumentResponse
from backend.app.services.document_service import save_document


router = APIRouter(prefix="/api/documents", tags=["Documents"])


@router.post("/upload", response_model=DocumentResponse, status_code=201)
async def upload_document(
    claim_id: int = Form(...),
    document_type: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    claim = db.query(Claim).filter(
        Claim.claim_id == claim_id,
        Claim.user_id == current_user.user_id
    ).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    original_name = Path(file.filename or "").name

    try:
        content = await file.read()
        file_path, file_hash = save_document(original_name, content)

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    finally:
        await file.close()

    new_document = Document(
        claim_id=claim_id,
        file_name=original_name,
        document_type=document_type,
        file_hash=file_hash,
        file_path=file_path
    )

    try:
        db.add(new_document)
        db.commit()
        db.refresh(new_document)
        return new_document
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not save document information"
        )


@router.get("/claim/{claim_id}", response_model=list[DocumentResponse])
def get_claim_documents(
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

    return db.query(Document).filter(
        Document.claim_id == claim_id
    ).all()
