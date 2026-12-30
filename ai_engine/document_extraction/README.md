# ClaimWise AI – Member 4 Document Extraction / OCR

This package provides a standalone document extraction engine and a small FastAPI service for the ClaimWise project.

## Features
- Accepts PDF and common image formats.
- Extracts embedded PDF text using PyMuPDF.
- Uses Tesseract OCR for scanned PDF pages and images.
- Classifies documents using keyword-based hints: repair invoice, policy, claim form, accident report.
- Extracts common fields: invoice number, vehicle number, policy number, invoice date, total amount and garage name.
- Returns page references, file SHA-256 hash, extracted fields and heuristic field indicators.

**Important:** `confidence` values are simple presence-based indicators, not calibrated OCR confidence probabilities. This is a prototype; validate extracted values against the original documents.

## Requirements

- Python 3.10+
- Tesseract OCR installed on the machine for scanned PDFs and image OCR.
- For PDFs with selectable text, OCR may not be needed.

Install Tesseract:
- Windows: install the Tesseract OCR Windows package and note the executable path.
- Ubuntu/Debian: `sudo apt install tesseract-ocr`
- macOS: `brew install tesseract`

## Setup

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

If Tesseract is not on PATH, pass its executable path to the CLI or set it in your integration code.

## Run extraction from command line

```bash
python -m scripts.extract path/to/invoice.pdf
```

Or:
```bash
python -m scripts.extract path/to/invoice.jpg --document-id DOC1001
```

Windows example with explicit Tesseract path:
```powershell
python -m scripts.extract .\sample_data\invoice.png --tesseract-cmd "C:\Program Files\Tesseract-OCR\tesseract.exe"
```

## Run the API

From this folder:
```bash
uvicorn document_extraction.api:app --reload --port 8001
```

Open:
- API docs: http://127.0.0.1:8001/docs
- Health check: http://127.0.0.1:8001/health

Endpoint:
`POST /extract` with multipart form field named `file`.

## Example response contract

```json
{
  "document_id": "DOC1001",
  "document_type": "repair_invoice",
  "file_name": "invoice.pdf",
  "sha256": "file-content-hash",
  "extracted_fields": {
    "invoice_number": "INV-2048",
    "vehicle_number": "TN09AB1234",
    "policy_number": null,
    "invoice_date": "20/11/2026",
    "total_amount": 25000.0,
    "garage_name": null
  },
  "confidence": {
    "invoice_number": 0.85,
    "vehicle_number": 0.85,
    "policy_number": 0.0,
    "invoice_date": 0.85,
    "total_amount": 0.85,
    "garage_name": 0.0
  },
  "source_references": [
    {"field": "invoice_number", "page": 1}
  ],
  "pages": [
    {
      "page": 1,
      "extraction_method": "pdf_text",
      "text": "..."
    }
  ]
}
```

This response is designed for Member 1 to consume. Coordinate exact field names and endpoint expectations with the backend lead before integration.

## Run tests

```bash
pytest -q
```

## GitHub contribution

Member 4 should work on:
`feature/ocr`

From the shared repository root, place this module under the team's agreed path, for example:
`ai_engine/document_extraction/`

Then:
```bash
git add ai_engine/document_extraction
git commit -m "Add OCR document extraction engine"
git push -u origin feature/ocr
```

Open a Pull Request into `main` after running tests.

## Security and review notes
- Do not commit real customer documents or personal information to GitHub.
- Validate file size and content type in the production upload pipeline.
- Store uploaded documents in controlled storage, not a public folder.
- OCR and field extraction can be wrong. Keep the source document and page reference available for human verification.
