
import pandas as pd

from ai_engine.anomaly_detection.similarity_checker import (
    detect_similar_documents
)

def test_similarity_detection():

    df = pd.DataFrame({
        "claim_id": ["CW001", "CW002", "CW003"],
        "invoice_description": [
            "vehicle front bumper replacement and repair",
            "vehicle front bumper replacement and repair revised",
            "complete windshield replacement"
        ]
    })

    results = detect_similar_documents(df, threshold=0.70)

    assert len(results) >= 1

    assert results[0]["anomaly_type"] == "similar_invoice_description"

    print("Similarity detection test passed!")