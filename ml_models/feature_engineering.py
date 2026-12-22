"""Leakage-aware feature engineering for the synthetic ClaimWise dataset.

All aggregate duplicate/frequency features are calculated only within the
DataFrame passed to build_features. For training, pass the training partition;
for evaluation, pass the held-out partition; for batch inference, pass the
current inference batch. Never pass anomaly_label or anomaly_type as features.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

TARGET_COLUMN = "anomaly_label"


def _clean_text(series: pd.Series) -> pd.Series:
    return series.fillna("").astype(str).str.lower().str.strip()


def _frequency(series: pd.Series) -> pd.Series:
    values = series.fillna("").astype(str).str.strip()
    values = values.mask(values.eq(""))
    counts = values.map(values.value_counts(dropna=True)).fillna(0)
    return counts.astype(float)


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    required = [
        "claim_amount_inr", "vehicle_make", "accident_date", "invoice_date",
        "invoice_description", "invoice_number", "document_hash", "garage_id",
    ]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing feature columns: {missing}")

    out = pd.DataFrame(index=df.index)
    amount = pd.to_numeric(df["claim_amount_inr"], errors="coerce").clip(lower=0)
    out["claim_amount_inr"] = amount
    out["log_claim_amount"] = np.log1p(amount)

    accident = pd.to_datetime(df["accident_date"], errors="coerce")
    invoice = pd.to_datetime(df["invoice_date"], errors="coerce")
    days = (invoice - accident).dt.days
    out["days_between_accident_and_invoice"] = days
    out["negative_date_gap"] = (days < 0).astype(int)

    make = df["vehicle_make"].fillna("Unknown").astype(str).str.strip()
    out["vehicle_make"] = make.replace("", "Unknown")

    desc = _clean_text(df["invoice_description"])
    out["description_character_count"] = desc.str.len()
    out["description_word_count"] = desc.str.split().str.len()
    out["description_has_revision"] = desc.str.contains(
        r"\b(?:revised|duplicate|copy|reissue|amended)\b", regex=True
    ).astype(int)
    out["description_has_repeated_part"] = desc.str.contains(
        r"\b(?:repeat|again|additional|multiple)\b", regex=True
    ).astype(int)

    # Frequency features are batch-relative, and are computed without labels.
    out["invoice_number_frequency"] = _frequency(df["invoice_number"])
    out["document_hash_frequency"] = _frequency(df["document_hash"])
    out["garage_claim_frequency"] = _frequency(df["garage_id"])
    out["description_frequency"] = _frequency(desc)
    out["invoice_number_repeated"] = (out["invoice_number_frequency"] > 1).astype(int)
    out["document_hash_repeated"] = (out["document_hash_frequency"] > 1).astype(int)

    # A robust amount outlier score, derived from this partition/batch only.
    median = amount.median()
    mad = (amount - median).abs().median()
    out["amount_robust_z"] = ((amount - median) / (1.4826 * mad)) if pd.notna(mad) and mad > 0 else 0.0
    return out.replace([np.inf, -np.inf], np.nan)


def get_labels(df: pd.DataFrame) -> pd.Series:
    if TARGET_COLUMN not in df.columns:
        raise ValueError(f"Dataset must contain '{TARGET_COLUMN}' for supervised training.")
    labels = pd.to_numeric(df[TARGET_COLUMN], errors="coerce")
    if labels.isna().any() or not set(labels.unique()).issubset({0, 1}):
        raise ValueError("anomaly_label must contain only non-missing 0/1 values.")
    return labels.astype(int)
