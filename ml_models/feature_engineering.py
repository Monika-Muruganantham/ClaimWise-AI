import pandas as pd

TARGET_COLUMN = "anomaly_label"

def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Build model inputs using only columns present in the supplied ClaimWise CSV.
    Do not pass claim IDs, invoice numbers, document hashes, or target columns
    into the models.
    """
    required = [
        "claim_amount_inr",
        "vehicle_make",
        "accident_date",
        "invoice_date",
        "invoice_description",
    ]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Missing feature columns: {missing}")

    features = pd.DataFrame(index=df.index)

    features["claim_amount_inr"] = pd.to_numeric(
        df["claim_amount_inr"], errors="coerce"
    )

    accident = pd.to_datetime(df["accident_date"], errors="coerce")
    invoice = pd.to_datetime(df["invoice_date"], errors="coerce")
    features["days_between_accident_and_invoice"] = (
        invoice - accident
    ).dt.days

    make = df["vehicle_make"].fillna("Unknown").astype(str).str.strip()
    features["vehicle_make"] = make.replace("", "Unknown")

    description = (
        df["invoice_description"].fillna("").astype(str).str.strip()
    )
    features["description_character_count"] = description.str.len()
    features["description_word_count"] = description.str.split().str.len()

    return features


def get_labels(df: pd.DataFrame) -> pd.Series:
    if TARGET_COLUMN not in df.columns:
        raise ValueError(f"Dataset must contain '{TARGET_COLUMN}' for supervised training.")

    labels = pd.to_numeric(df[TARGET_COLUMN], errors="coerce")
    if labels.isna().any():
        raise ValueError("The anomaly_label column contains missing or non-numeric values.")

    labels = labels.astype(int)
    if not set(labels.unique()).issubset({0, 1}):
        raise ValueError("anomaly_label must contain only 0 (normal) and 1 (anomaly).")

    return labels
