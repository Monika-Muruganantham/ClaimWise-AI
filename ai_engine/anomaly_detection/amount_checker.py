
def detect_unusual_amounts(df):

    amounts = df["claim_amount_inr"]

    q1 = amounts.quantile(0.25)
    q3 = amounts.quantile(0.75)

    iqr = q3 - q1

    upper_limit = q3 + (1.5 * iqr)

    results = []

    unusual = df[
        amounts > upper_limit
    ]

    for _, row in unusual.iterrows():

        results.append({
            "claim_id": row["claim_id"],
            "anomaly_type": "unusually_high_amount",
            "severity": "high",
            "claim_amount_inr": float(row["claim_amount_inr"]),
            "threshold": round(float(upper_limit), 2),
            "reason": "Claim amount exceeds the statistical upper limit."
        })

    return results