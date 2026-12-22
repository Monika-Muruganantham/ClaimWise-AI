from pathlib import Path
from ai_engine.anomaly_detection.detector import detect_anomalies

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "sample_data" / "claimwise_anomaly_detection_2000_records.csv"

def test_complete_detector():
    result = detect_anomalies(CSV_PATH)
    assert result["total_claims_processed"] == 2000
    assert result["total_anomalies_detected"] > 0
    assert result["total_flagged_claims"] > 0
    assert result["results"]
