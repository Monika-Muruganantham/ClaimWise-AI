
import pandas as pd

from ai_engine.anomaly_detection.invoice_checker import (
    detect_repeated_invoices
)

def test_invoice_detection():

    df = pd.DataFrame({
        "claim_id": ["CW001", "CW002", "CW003"],
        "invoice_number": ["INV100", "INV100", "INV200"]
    })

    results = detect_repeated_invoices(df)

    assert len(results) == 2

    assert results[0]["anomaly_type"] == "repeated_invoice_number"

    print("Invoice detection test passed!")