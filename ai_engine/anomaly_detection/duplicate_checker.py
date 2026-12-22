
import pandas as pd

def detect_duplicate_documents(df):

    duplicates = df[
        df.duplicated(
            subset=["document_hash"],
            keep=False
        )
    ]

    results = []

    for _, row in duplicates.iterrows():

        matching_claims = df[
            (df["document_hash"] == row["document_hash"]) &
            (df["claim_id"] != row["claim_id"])
        ]["claim_id"].tolist()

        results.append({
            "claim_id": row["claim_id"],
            "anomaly_type": "duplicate_document",
            "severity": "high",
            "reason": "Identical document hash found.",
            "matched_claim_ids": matching_claims
        })

    return results
csv_path = r"C:\Users\Deepalakshmi\Downloads\Claimwise-AI\sample_data\claimwise_anomaly_detection_2000_records.csv"
def detect_from_csv(csv_path):

    df = pd.read_csv(csv_path)

    return detect_duplicate_documents(df)