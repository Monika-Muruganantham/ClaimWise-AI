# ClaimWise AI — Member 5 Dashboard

A Streamlit dashboard for the motor-insurance claim verification project.

## Features
- KPI cards: total claims, flagged claims, claim value, flag rate
- Claim status chart and claim-volume trend
- Anomaly category counts: duplicate documents, repeated invoices, unusual claim amounts
- Search-by-selection claim investigation panel
- Filters for status, claim amount and flagged-only claims
- CSV upload and filtered CSV export
- Optional connection to a backend API returning JSON

## Requirements
- Python 3.9+
- pip

## Run locally (Windows)
1. Extract this ZIP.
2. Open the extracted folder in VS Code.
3. Open Terminal and run:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   streamlit run app.py
   ```

4. Open the local URL printed by Streamlit (usually http://localhost:8501).

## CSV format

Required columns:
- `claim_id`
- `customer`
- `vehicle`
- `claim_amount`
- `claim_date`
- `status`

Optional anomaly columns:
- `duplicate_document` (true/false)
- `repeated_invoice` (true/false)
- `similarity_score` (0 to 1)
- `amount_anomaly` (true/false)
- `anomaly_score` (0 to 1)
- `anomaly_reason` (text)

A sample CSV is provided in `data/sample_claims.csv`.

## Connect your team's backend

Select **Connect API** in the sidebar and enter the endpoint URL.

The endpoint should return either:
- a JSON list of claim objects, or
- a JSON object with a `claims` array.

Example:
```json
{
  "claims": [
    {
      "claim_id": "CLM-2001",
      "customer": "Sample Customer",
      "vehicle": "TN 01 AB 1234",
      "claim_amount": 25000,
      "claim_date": "2026-12-20",
      "status": "Under Review",
      "duplicate_document": false,
      "repeated_invoice": false,
      "amount_anomaly": false,
      "anomaly_score": 0.12,
      "anomaly_reason": ""
    }
  ]
}
```

If your backend uses different field names or requires authentication, the API adapter in `app.py` must be adjusted to match it. This dashboard is a standalone starter and is not automatically wired to the team's existing backend.

## Important
The sample data is fictional and only for demonstrating the dashboard. Replace it with your team's actual API or CSV output before presenting project results. An anomaly flag is not a fraud determination.
