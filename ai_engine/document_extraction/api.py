from pathlib import Path
from tempfile import NamedTemporaryFile

from fastapi import FastAPI, File, HTTPException, UploadFile

from .extractor import process_document, SUPPORTED_EXTENSIONS

app = FastAPI(
    title="ClaimWise Document Extraction API",
    description="OCR and structured field extraction service for ClaimWise AI.",
    version="1.0.0",
)

@app.get("/health")
def health():
    return {"status": "ok", "service": "document-extraction"}

@app.post("/extract")
async def extract_document(file: UploadFile = File(...)):
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in SUPPORTED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Unsupported file type.")
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    temp_path = None
    try:
        with NamedTemporaryFile(delete=False, suffix=suffix) as temp:
            temp.write(content)
            temp_path = Path(temp.name)
        return process_document(temp_path, document_id=Path(file.filename).stem)
    except Exception as exc:
        raise HTTPException(status_code=422, detail=f"Document processing failed: {exc}")
    finally:
        if temp_path and temp_path.exists():
            temp_path.unlink()
