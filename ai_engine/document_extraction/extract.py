import argparse
import json
from document_extraction.extractor import process_document

parser = argparse.ArgumentParser(description="Extract ClaimWise fields from a PDF or image.")
parser.add_argument("file", help="Path to PDF or image")
parser.add_argument("--document-id", default=None)
parser.add_argument("--tesseract-cmd", default=None, help="Optional path to tesseract executable")
args = parser.parse_args()

result = process_document(args.file, document_id=args.document_id, tesseract_cmd=args.tesseract_cmd)
print(json.dumps(result, indent=2, ensure_ascii=False))
