"""Rule-based anomaly detector used alongside the ML model."""
import argparse
from pathlib import Path
import pandas as pd
from ai_engine.anomaly_detection.duplicate_checker import detect_duplicate_documents
from ai_engine.anomaly_detection.invoice_checker import detect_repeated_invoices
from ai_engine.anomaly_detection.similarity_checker import detect_similar_documents
from ai_engine.anomaly_detection.amount_checker import detect_unusual_amounts

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CSV = ROOT / "sample_data" / "claimwise_anomaly_detection_2000_records.csv"


def detect_anomalies(csv_path=DEFAULT_CSV):
    df = pd.read_csv(csv_path)
    required = ["claim_id", "invoice_number", "document_hash", "invoice_description", "claim_amount_inr"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    df["claim_amount_inr"] = pd.to_numeric(df["claim_amount_inr"], errors="coerce")
    df = df.dropna(subset=["claim_amount_inr"])
    duplicate_results = detect_duplicate_documents(df)
    invoice_results = detect_repeated_invoices(df)
    similarity_results = detect_similar_documents(df)
    amount_results = detect_unusual_amounts(df)
    all_results = duplicate_results + invoice_results + similarity_results + amount_results
    flagged = sorted({r["claim_id"] for r in all_results})
    return {
      "total_claims_processed": len(df), "total_anomalies_detected": len(all_results),
      "total_flagged_claims": len(flagged), "flagged_claim_ids": flagged,
      "anomaly_summary": {"duplicate_documents": len(duplicate_results),
        "repeated_invoices": len(invoice_results), "similar_documents": len(similarity_results),
        "unusual_amounts": len(amount_results)}, "results": all_results,
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run ClaimWise rule-based anomaly detection")
    parser.add_argument("--csv", default=str(DEFAULT_CSV))
    args = parser.parse_args()
    result = detect_anomalies(args.csv)
    print("===== CLAIMWISE AI ANOMALY REPORT =====")
    print("Claims processed:", result["total_claims_processed"])
    print("Flagged claims:", result["total_flagged_claims"])
    print("Anomaly summary:", result["anomaly_summary"])
    for item in result["results"][:10]: print(item)
