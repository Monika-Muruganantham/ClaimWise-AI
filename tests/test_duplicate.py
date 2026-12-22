
import pandas as pd

from ai_engine.anomaly_detection.duplicate_checker import (
    detect_duplicate_documents
)

def test_duplicate_detection():

    df = pd.DataFrame({
        "claim_id": ["CW001", "CW002", "CW003"],
        "document_hash": ["HASH1", "HASH1", "HASH2"]
    })

    results = detect_duplicate_documents(df)

    assert len(results) == 2

    assert results[0]["anomaly_type"] == "duplicate_document"

    print("Duplicate detection test passed!")