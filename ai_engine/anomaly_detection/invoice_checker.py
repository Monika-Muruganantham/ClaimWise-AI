
def detect_repeated_invoices(df):

    valid = df[
        df["invoice_number"].notna() &
        (df["invoice_number"].astype(str).str.strip() != "")
    ]

    duplicated = valid[
        valid.duplicated(
            subset=["invoice_number"],
            keep=False
        )
    ]

    results = []

    for _, row in duplicated.iterrows():

        matching_claims = valid[
            (valid["invoice_number"] == row["invoice_number"]) &
            (valid["claim_id"] != row["claim_id"])
        ]["claim_id"].tolist()

        results.append({
            "claim_id": row["claim_id"],
            "anomaly_type": "repeated_invoice_number",
            "severity": "high",
            "invoice_number": row["invoice_number"],
            "matched_claim_ids": matching_claims,
            "reason": "Invoice number appears in multiple claims."
        })

    return results