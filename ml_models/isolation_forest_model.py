"""Unsupervised companion model. Kept separate from supervised metrics."""
import argparse
from pathlib import Path
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import IsolationForest
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from ml_models.feature_engineering import build_features

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CSV = ROOT / "sample_data" / "claimwise_anomaly_detection_2000_records.csv"
DEFAULT_MODEL = ROOT / "ml_models" / "claimwise_isolation_forest.joblib"
NUMERIC = ["claim_amount_inr", "log_claim_amount", "days_between_accident_and_invoice",
 "negative_date_gap", "description_character_count", "description_word_count",
 "description_has_revision", "description_has_repeated_part", "invoice_number_frequency",
 "document_hash_frequency", "garage_claim_frequency", "description_frequency",
 "invoice_number_repeated", "document_hash_repeated", "amount_robust_z"]


def create_pipeline(contamination=0.04):
    prep = ColumnTransformer([
      ("num", Pipeline([("imputer", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), NUMERIC),
      ("cat", Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),
                         ("ohe", OneHotEncoder(handle_unknown="ignore"))]), ["vehicle_make"]),
    ])
    return Pipeline([("preprocessing", prep), ("detector", IsolationForest(
      n_estimators=400, contamination=contamination, random_state=42, n_jobs=-1))])


def train(csv_path=DEFAULT_CSV, model_path=DEFAULT_MODEL, contamination=0.04):
    df = pd.read_csv(csv_path)
    x = build_features(df)
    model = create_pipeline(contamination).fit(x)
    raw = model.predict(x)
    results = pd.DataFrame({"claim_id": df.get("claim_id", df.index),
      "isolation_anomaly_flag": (raw == -1).astype(int),
      "isolation_anomaly_score": -model.decision_function(x)})
    model_path = Path(model_path); model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path)
    print("Records:", len(df), "potential anomalies:", int((raw == -1).sum()))
    print(results.sort_values("isolation_anomaly_score", ascending=False).head(10).to_string(index=False))
    return model, results

if __name__ == "__main__":
    p=argparse.ArgumentParser(); p.add_argument("--csv",default=str(DEFAULT_CSV)); p.add_argument("--model-out",default=str(DEFAULT_MODEL)); p.add_argument("--contamination",type=float,default=.04)
    a=p.parse_args()
    if not 0 < a.contamination <= .5: p.error("contamination must be in (0, 0.5]")
    train(a.csv,a.model_out,a.contamination)
