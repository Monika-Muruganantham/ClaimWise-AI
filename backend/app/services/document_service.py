
import hashlib
from pathlib import Path

UPLOAD_DIR = Path("backend/uploads")
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB

ALLOWED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg"}


def calculate_file_hash(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def save_document(file_name: str, content: bytes) -> tuple[str, str]:
    extension = Path(file_name).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError("Unsupported file type")

    if not content:
        raise ValueError("Empty files are not allowed")

    if len(content) > MAX_FILE_SIZE:
        raise ValueError("File size exceeds 5 MB limit")

    file_hash = calculate_file_hash(content)

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    # Store using the hash rather than the original filename
    stored_name = f"{file_hash}{extension}"
    file_path = UPLOAD_DIR / stored_name

    if not file_path.exists():
        file_path.write_bytes(content)

    return str(file_path), file_hash
