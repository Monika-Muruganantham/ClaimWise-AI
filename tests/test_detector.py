
from ai_engine.anomaly_detection.detector import (
    detect_anomalies
)

CSV_PATH = (
    r"C:\Users\Deepalakshmi\Downloads\Claimwise-AI\sample_data\claimwise_anomaly_detection_2000_records.csv"
)

def test_complete_detector():

    result = detect_anomalies(CSV_PATH)

    assert result["total_claims_processed"] == 2000

    assert result["total_anomalies_detected"] > 0

    assert result["total_flagged_claims"] > 0

    assert len(result["results"]) > 0

    print("\nComplete anomaly detection test passed!")

    print("Claims processed:",
          result["total_claims_processed"])

    print("Anomalies:",
          result["total_anomalies_detected"])

    print("Flagged claims:",
          result["total_flagged_claims"])