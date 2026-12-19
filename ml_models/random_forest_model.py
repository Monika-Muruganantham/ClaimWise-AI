import argparse
from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    average_precision_score,
    precision_recall_fscore_support,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from ai_engine.anomaly_detection.ml_models.feature_engineering import (
    build_features,
    get_labels,
)

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_CSV = ROOT / "sample_data" / "claimwise_anomaly_detection_2000_records.csv"
DEFAULT_MODEL = ROOT / "ai_engine" / "anomaly_detection" / "ml_models" / "random_forest_claim_model.joblib"


def create_pipeline():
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

    classifier = RandomForestClassifier(
        n_estimators=300,
        class_weight="balanced",
        random_state=42,
        min_samples_leaf=2,
    )

    return Pipeline([
        ("preprocessing", preprocessing),
        ("classifier", classifier),
    ])


def train(csv_path=DEFAULT_CSV, model_path=DEFAULT_MODEL):
    df = pd.read_csv(csv_path)
    X = build_features(df)
    y = get_labels(df)

    if y.nunique() != 2:
        raise ValueError("Random Forest training requires both normal (0) and anomaly (1) labels.")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    model = create_pipeline()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, list(model.classes_).index(1)]

    print("\n===== RANDOM FOREST EVALUATION =====")
    print("Test records:", len(y_test))
    print("Confusion matrix [ [TN, FP], [FN, TP] ]:")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))
    print("\nClassification report:")
    print(classification_report(y_test, predictions, labels=[0, 1], target_names=["Normal", "Anomaly"], zero_division=0))
    print("PR-AUC:", round(average_precision_score(y_test, probabilities), 4))

    model_path = Path(model_path)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path)
    print(f"\nSaved trained model to: {model_path}")

    return model


def predict_claims(model, df, threshold=0.5):
    """Return claim-level ML predictions; this does not automatically reject claims."""
    X = build_features(df)
    probabilities = model.predict_proba(X)[:, list(model.classes_).index(1)]
    output = pd.DataFrame({
        "claim_id": df["claim_id"].values if "claim_id" in df.columns else df.index,
        "ml_anomaly_probability": probabilities,
        "ml_anomaly_flag": (probabilities >= threshold).astype(int),
    })
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train ClaimWise Random Forest anomaly classifier.")
    parser.add_argument("--csv", default=str(DEFAULT_CSV), help="Path to ClaimWise CSV dataset.")
    parser.add_argument("--model-out", default=str(DEFAULT_MODEL), help="Where to save the trained model.")
    args = parser.parse_args()
    train(args.csv, args.model_out)
