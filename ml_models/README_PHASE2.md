# ClaimWise Phase 2 — Machine Learning

Run from the repository root:

```bash
python -m ml_models.random_forest_model
python -m ml_models.random_forest_model --model random_forest
python -m ml_models.isolation_forest_model
```

The supervised model uses amount and log-amount, accident-to-invoice day gap, date validity, vehicle make, description length/text, invoice-number frequency, document-hash frequency, garage frequency, and repeated-ID indicators. The label and anomaly type are excluded from features.

The model chooses a decision threshold on validation data and reports test accuracy, anomaly precision/recall/F1, PR-AUC, ROC-AUC and confusion matrix. Duplicate-frequency features are batch-relative and must be computed from the current batch or historical records available at prediction time.

See the top-level README for setup and interpretation notes. This is a synthetic-data experiment, not a real-world fraud-performance claim.
