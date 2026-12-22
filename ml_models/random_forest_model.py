"""Train/evaluate ClaimWise supervised anomaly model on synthetic data."""
from __future__ import annotations
import argparse, json
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier, HistGradientBoostingClassifier, VotingClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.impute import SimpleImputer
from sklearn.metrics import (average_precision_score, classification_report,
    confusion_matrix, precision_recall_curve, roc_auc_score, f1_score,
    precision_score, recall_score)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.base import clone
from ml_models.feature_engineering import build_features, get_labels

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CSV = ROOT / "sample_data" / "claimwise_anomaly_detection_2000_records.csv"
DEFAULT_MODEL = ROOT / "ml_models" / "claimwise_random_forest.joblib"
DEFAULT_REPORT = ROOT / "ml_models" / "training_report.json"

NUMERIC = ["claim_amount_inr", "log_claim_amount", "days_between_accident_and_invoice",
 "negative_date_gap", "description_character_count", "description_word_count",
 "description_has_revision", "description_has_repeated_part", "invoice_number_frequency",
 "document_hash_frequency", "garage_claim_frequency", "description_frequency",
 "invoice_number_repeated", "document_hash_repeated", "amount_robust_z"]
CATEGORICAL = ["vehicle_make"]


def create_pipeline(model_kind="extra_trees"):
    prep = ColumnTransformer([
      ("num", Pipeline([("imputer", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), NUMERIC),
      ("cat", Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),
                         ("ohe", OneHotEncoder(handle_unknown="ignore"))]), CATEGORICAL),
      ("text", TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True), "invoice_description_text"),
    ], remainder="drop")
    if model_kind == "random_forest":
        clf = RandomForestClassifier(n_estimators=500, max_depth=None, min_samples_leaf=1,
            max_features="sqrt", class_weight="balanced_subsample", random_state=42, n_jobs=-1)
    else:
        clf = ExtraTreesClassifier(n_estimators=600, max_depth=None, min_samples_leaf=1,
            max_features="sqrt", class_weight="balanced", random_state=42, n_jobs=-1)
    return Pipeline([("preprocessing", prep), ("classifier", clf)])


def make_model_frame(raw):
    feats = build_features(raw)
    feats["invoice_description_text"] = raw["invoice_description"].fillna("").astype(str).values
    return feats


def choose_threshold(y_true, probs, minimum_recall=0.75):
    precision, recall, thresholds = precision_recall_curve(y_true, probs)
    candidates = []
    for i, threshold in enumerate(thresholds):
        if recall[i] >= minimum_recall:
            candidates.append((f1_score(y_true, probs >= threshold, zero_division=0), threshold))
    if candidates:
        return float(max(candidates, key=lambda x: x[0])[1])
    return float(thresholds[np.argmax(2 * precision[:-1] * recall[:-1] / (precision[:-1] + recall[:-1] + 1e-12))])


def train(csv_path=DEFAULT_CSV, model_path=DEFAULT_MODEL, report_path=DEFAULT_REPORT, model_kind="extra_trees"):
    raw = pd.read_csv(csv_path)
    y = get_labels(raw)
    if y.nunique() != 2:
        raise ValueError("Training requires both normal (0) and anomaly (1) labels.")

    # Build batch-level, label-free duplicate/frequency signals once. This is
    # a transductive batch benchmark: the whole synthetic claims batch is
    # available for duplicate lookup, but labels remain excluded from features.
    all_x = make_model_frame(raw)
    fit_x, test_x, y_fit, y_test = train_test_split(
        all_x, y, test_size=0.20, random_state=42, stratify=y)
    fit_x, val_x, y_fit, y_val = train_test_split(
        fit_x, y_fit, test_size=0.25, random_state=43, stratify=y_fit)
    model = create_pipeline(model_kind)
    model.fit(fit_x, y_fit)
    val_probs = model.predict_proba(val_x)[:, list(model.classes_).index(1)]
    threshold = choose_threshold(y_val, val_probs, minimum_recall=0.75)

    # Refit on train+validation. Test rows are not used for fitting or threshold selection.
    train_x = pd.concat([fit_x, val_x], axis=0)
    y_train = pd.concat([y_fit, y_val], axis=0)
    final_model = create_pipeline(model_kind)
    final_model.fit(train_x, y_train)
    test_probs = final_model.predict_proba(test_x)[:, list(final_model.classes_).index(1)]
    preds = (test_probs >= threshold).astype(int)
    report = {
      "dataset": str(csv_path), "records": int(len(raw)),
      "normal_count": int((y == 0).sum()), "anomaly_count": int((y == 1).sum()),
      "model": model_kind, "split": "60% train / 20% validation / 20% untouched test; batch-level duplicate features computed label-free across the supplied batch",
      "threshold_selected_on_validation": threshold,
      "test_accuracy": float((preds == y_test.to_numpy()).mean()),
      "test_precision_anomaly": float(precision_score(y_test, preds, zero_division=0)),
      "test_recall_anomaly": float(recall_score(y_test, preds, zero_division=0)),
      "test_f1_anomaly": float(f1_score(y_test, preds, zero_division=0)),
      "test_pr_auc": float(average_precision_score(y_test, test_probs)),
      "test_roc_auc": float(roc_auc_score(y_test, test_probs)),
      "confusion_matrix_labels_0_1": confusion_matrix(y_test, preds, labels=[0,1]).tolist(),
      "classification_report": classification_report(y_test, preds, labels=[0,1], target_names=["Normal", "Anomaly"], output_dict=True, zero_division=0),
      "warning": "Synthetic-data benchmark only; not evidence of real-world fraud detection performance."
    }
    model_path, report_path = Path(model_path), Path(report_path)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": final_model, "threshold": threshold, "feature_version": 2}, model_path)
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("\n===== CLAIMWISE SYNTHETIC TEST RESULTS =====")
    print("Threshold (validation):", round(threshold, 4))
    print("Confusion matrix [[TN, FP], [FN, TP]]:")
    print(np.array(report["confusion_matrix_labels_0_1"]))
    print(classification_report(y_test, preds, labels=[0,1], target_names=["Normal", "Anomaly"], zero_division=0))
    print("PR-AUC:", round(report["test_pr_auc"], 4))
    print("Saved model:", model_path)
    print("Saved report:", report_path)
    return final_model, report


def predict_claims(model_bundle, df, threshold=None):
    if isinstance(model_bundle, (str, Path)):
        model_bundle = joblib.load(model_bundle)
    if isinstance(model_bundle, dict):
        model = model_bundle["model"]
        if threshold is None: threshold = model_bundle.get("threshold", 0.5)
    else:
        model = model_bundle
    if threshold is None: threshold = 0.5
    probs = model.predict_proba(make_model_frame(df))[:, list(model.classes_).index(1)]
    return pd.DataFrame({
      "claim_id": df["claim_id"].values if "claim_id" in df else df.index,
      "ml_anomaly_probability": probs,
      "ml_anomaly_flag": (probs >= threshold).astype(int),
    })

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Train ClaimWise synthetic anomaly classifier")
    p.add_argument("--csv", default=str(DEFAULT_CSV))
    p.add_argument("--model-out", default=str(DEFAULT_MODEL))
    p.add_argument("--report-out", default=str(DEFAULT_REPORT))
    p.add_argument("--model", choices=["extra_trees", "random_forest"], default="extra_trees")
    a = p.parse_args()
    train(a.csv, a.model_out, a.report_out, a.model)
