import argparse
from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import IsolationForest
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from ai_engine.anomaly_detection.ml_models.feature_engineering import build_features

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_CSV = ROOT / "sample_data" / "claimwise_anomaly_detection_2000_records.csv"
DEFAULT_MODEL = ROOT / "ai_engine" / "anomaly_detection" / "ml_models" / "isolation_forest_claim_model.joblib"


def create_pipeline(contamination=0.04):
    numeric_features = [
        "claim_amount_inr",
        "days_between_accident_and_invoice",
        "description_character_count",
        "description_word_count",
    ]
    categorical_features = ["vehicle_make"]

    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore")),
    ])
    preprocessing = ColumnTransformer([
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features),
    ])

    detector = IsolationForest(
        n_estimators=300,
        contamination=contamination,
        random_state=42,
    )
    return Pipeline([
        ("preprocessing", preprocessing),
        ("detector", detector),
    ])


def train(csv_path=DEFAULT_CSV, model_path=DEFAULT_MODEL, contamination=0.04):
    df = pd.read_csv(csv_path)
    X = build_features(df)

    model = create_pipeline(contamination=contamination)
    model.fit(X)

    # Isolation Forest returns 1 for inliers and -1 for outliers.
    raw_predictions = model.predict(X)
    anomaly_flags = (raw_predictions == -1).astype(int)
    anomaly_scores = -model.decision_function(X)  # Higher means more unusual.

    results = pd.DataFrame({
        "claim_id": df["claim_id"].values if "claim_id" in df.columns else df.index,
        "isolation_anomaly_flag": anomaly_flags,
        "isolation_anomaly_score": anomaly_scores,
    }).sort_values("isolation_anomaly_score", ascending=False)

    print("\n===== ISOLATION FOREST RESULTS =====")
    print("Records processed:", len(df))
    print("Potential anomalies:", int(anomaly_flags.sum()))
    print("\nTop 10 unusual claims:")
    print(results.head(10).to_string(index=False))

    model_path = Path(model_path)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path)
    print(f"\nSaved trained model to: {model_path}")

    return model, results


def predict_claims(model, df):
    X = build_features(df)
    raw_predictions = model.predict(X)
    return pd.DataFrame({
        "claim_id": df["claim_id"].values if "claim_id" in df.columns else df.index,
        "isolation_anomaly_flag": (raw_predictions == -1).astype(int),
        "isolation_anomaly_score": -model.decision_function(X),
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train ClaimWise Isolation Forest anomaly detector.")
    parser.add_argument("--csv", default=str(DEFAULT_CSV), help="Path to ClaimWise CSV dataset.")
    parser.add_argument("--model-out", default=str(DEFAULT_MODEL), help="Where to save the trained model.")
    parser.add_argument("--contamination", type=float, default=0.04, help="Expected outlier proportion (0 to 0.5).")
    args = parser.parse_args()

    if not 0 < args.contamination <= 0.5:
        parser.error("--contamination must be greater than 0 and at most 0.5")

    train(args.csv, args.model_out, args.contamination)
