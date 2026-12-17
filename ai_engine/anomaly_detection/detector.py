
import pandas as pd

from ai_engine.anomaly_detection.duplicate_checker import (
    detect_duplicate_documents
)

from ai_engine.anomaly_detection.invoice_checker import (
    detect_repeated_invoices
)

from ai_engine.anomaly_detection.similarity_checker import (
    detect_similar_documents
)

from ai_engine.anomaly_detection.amount_checker import (
    detect_unusual_amounts
)
csv_path = r"C:\Users\Deepalakshmi\Downloads\Claimwise-AI\sample_data\claimwise_anomaly_detection_2000_records.csv"
def detect_anomalies(csv_path):
    df = pd.read_csv(csv_path)

    required_columns = [
        "claim_id",
        "invoice_number",
        "document_hash",
        "invoice_description",
        "claim_amount_inr"
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    df["claim_amount_inr"] = pd.to_numeric(
        df["claim_amount_inr"],
        errors="coerce"
    )

    df = df.dropna(subset=["claim_amount_inr"])

    # Run all four algorithms
    duplicate_results = detect_duplicate_documents(df)

    invoice_results = detect_repeated_invoices(df)

    similarity_results = detect_similar_documents(df)

    amount_results = detect_unusual_amounts(df)

    # Combine all findings
    all_results = (
        duplicate_results +
        invoice_results +
        similarity_results +
        amount_results
    )

    # Get unique suspicious claim IDs
    flagged_claims = sorted({
        result["claim_id"]
        for result in all_results
    })

    return {
        "total_claims_processed": len(df),
        "total_anomalies_detected": len(all_results),
        "total_flagged_claims": len(flagged_claims),
        "flagged_claim_ids": flagged_claims,
        "anomaly_summary": {
            "duplicate_documents": len(duplicate_results),
            "repeated_invoices": len(invoice_results),
            "similar_documents": len(similarity_results),
            "unusual_amounts": len(amount_results)
        },
        "results": all_results
    }

if __name__ == "__main__":

    CSV_PATH = (
        r"C:\Users\Deepalakshmi\Downloads\Claimwise-AI\sample_data\claimwise_anomaly_detection_2000_records.csv"
    )

    output = detect_anomalies(CSV_PATH)

    print("\n===== CLAIMWISE AI ANOMALY REPORT =====")

    print(
        "Claims processed:",
        output["total_claims_processed"]
    )

    print(
        "Total anomalies:",
        output["total_anomalies_detected"]
    )

    print(
        "Flagged claims:",
        output["total_flagged_claims"]
    )

    print("\nAnomaly summary:")

    for name, count in output["anomaly_summary"].items():
        print(f"{name}: {count}")

    print("\nFirst 10 findings:")

    for result in output["results"][:10]:
        print(result)