
import pandas as pd

from ai_engine.anomaly_detection.amount_checker import (
    detect_unusual_amounts
)

def test_amount_detection():

    df = pd.DataFrame({
        "claim_id": [
            "CW001", "CW002", "CW003", "CW004",
            "CW005", "CW006", "CW007", "CW008"
        ],
        "claim_amount_inr": [
            10000, 12000, 11000, 13000,
            9000, 14000, 11000, 500000
        ]
    })

    results = detect_unusual_amounts(df)

    assert len(results) >= 1

    assert any(
        result["claim_id"] == "CW008"
        for result in results
    )

    print("Amount detection test passed!")