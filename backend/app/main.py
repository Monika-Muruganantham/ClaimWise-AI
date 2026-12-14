
from fastapi import FastAPI

app = FastAPI(
    title="ClaimWise AI",
    description=(
        "Explainable Motor Insurance Claim "
        "Verification and Anomaly Detection System"
    ),
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "project": "ClaimWise AI",
        "message": "Backend is running successfully",
        "status": "active"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ClaimWise AI Backend"
    }
