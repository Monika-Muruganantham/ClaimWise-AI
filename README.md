
# ClaimWise AI - Anomaly Detection Engine

## Project
Motor Insurance Claim Anomaly Detection

## Developer
Member 2 - Anomaly Detection Developer

## Objective
Identify suspicious patterns in motor insurance
claims using Python-based detection algorithms.

## Features

### 1. Duplicate Document Detection
Uses document hashes to identify identical documents.

### 2. Repeated Invoice Detection
Identifies invoice numbers appearing in multiple claims.

### 3. Similarity Detection
Uses TF-IDF and Cosine Similarity to compare
invoice descriptions.

### 4. Unusual Claim Amount Detection
Uses the Interquartile Range (IQR) method
to identify unusually high claim amounts.

## Technologies
- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF
- Cosine Similarity
- SHA-256
- Pytest

## Dataset
2000 synthetic motor insurance claim records.

## Execution

Run the complete detection engine:

python -m ai_engine.anomaly_detection.detector

Run tests:

python -m pytest ai_engine/anomaly_detection/tests/ -v