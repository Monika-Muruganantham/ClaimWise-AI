# ClaimWise Phase 2 - Machine Learning

This folder adds two ML models without changing the existing Phase 1 rule-based modules.

## Models

1. `random_forest_model.py`: supervised classifier trained using `anomaly_label`.
2. `isolation_forest_model.py`: unsupervised outlier detector; it does not use `anomaly_label`.

## Features used

- `claim_amount_inr`
- `accident_date` and `invoice_date` (converted into day difference)
- `vehicle_make`
- `invoice_description` (character and word counts)

The following columns are deliberately excluded from model inputs:
`claim_id`, `customer_id`, `vehicle_number`, `invoice_number`,
`document_hash`, `anomaly_label`, and `anomaly_type`.

## Install

From the repository root:

```bash
pip install -r requirements.txt
```

Add `joblib` to `requirements.txt` if it is not already installed:

```text
joblib
```

## Run from repository root

```bash
python -m ai_engine.anomaly_detection.ml_models.random_forest_model
python -m ai_engine.anomaly_detection.ml_models.isolation_forest_model
```

Optional CSV path:

```bash
python -m ai_engine.anomaly_detection.ml_models.random_forest_model --csv sample_data/claimwise_anomaly_detection_2000_records.csv
```

## Important evaluation note

The dataset contains only 80 labelled anomalies out of 2,000 records (4%). The Random Forest uses a stratified random train/test split as a first baseline. Because repeated invoice/document records may be related, this split can overestimate generalisation if related records appear in both sets. Before reporting final research results, use a group-aware split that keeps related claims together and validate on a separate, realistic dataset.

Isolation Forest's `contamination=0.04` is an assumed expected outlier fraction, not a learned fact. Tune it on validation data and compare its flags with verified labels.

Neither model should automatically reject a claim. Treat the output as a review signal for a human investigator.
