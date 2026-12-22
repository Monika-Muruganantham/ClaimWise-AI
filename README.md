# ClaimWise AI — Anomaly Detection Engine

**Member 2: Anomaly Detection Developer**  
Project: synthetic motor-insurance claim anomaly detection.

## What is included

### Rule-based checks (Phase 1)
- Duplicate document-hash detection.
- Repeated invoice-number detection.
- TF-IDF/cosine similarity between invoice descriptions.
- IQR-based unusually high claim amount detection.

### Machine-learning checks (Phase 2)
- Supervised Extra Trees / Random Forest classifier.
- Unsupervised Isolation Forest companion model.
- Engineered amount, date-gap, description, invoice-frequency, document-frequency and garage-frequency features.
- Validation-based decision threshold selection and test metrics (accuracy, precision, recall, F1, PR-AUC and ROC-AUC).

## Dataset

`sample_data/claimwise_anomaly_detection_2000_records.csv` contains 2,000 synthetic records: 1,920 normal and 80 labelled anomalies (4%). No real customer or insurer records are required for this demonstration.

## Setup

Run all commands from the project root (the folder containing `README.md`):

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install packages:
```bash
pip install -r requirements.txt
```

## Run Phase 1 rule-based detector

```bash
python -m ai_engine.anomaly_detection.detector
```

Optional dataset path:
```bash
python -m ai_engine.anomaly_detection.detector --csv sample_data/claimwise_anomaly_detection_2000_records.csv
```

## Train the improved supervised model

Default Extra Trees model:
```bash
python -m ml_models.random_forest_model
```

Random Forest alternative:
```bash
python -m ml_models.random_forest_model --model random_forest
```

The script saves:
- `ml_models/claimwise_random_forest.joblib` — trained model bundle and selected threshold.
- `ml_models/training_report.json` — test metrics and confusion matrix.

Custom dataset path:
```bash
python -m ml_models.random_forest_model --csv sample_data/claimwise_anomaly_detection_2000_records.csv
```

## Run Isolation Forest

```bash
python -m ml_models.isolation_forest_model
```

## Run tests

```bash
python -m pytest tests -v
```

## Important evaluation notes

- `anomaly_label` is used only as the supervised target. `anomaly_type` is never used as a feature.
- The supervised evaluation uses a stratified 60% train / 20% validation / 20% test split. The threshold is selected on validation data; the test set is held out from fitting and threshold selection.
- Duplicate/frequency features are calculated from the supplied claims batch without using labels. This is a **batch-level/transductive** setup: the full batch is available for duplicate lookup. For a streaming production system, compute frequencies against historical records available at prediction time.
- The dataset is synthetic. Reported scores measure performance on this synthetic benchmark only; they do not establish real-world fraud detection performance.
- Model flags are review signals, not automatic claim rejection decisions.
