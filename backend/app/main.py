
from fastapi import FastAPI

from backend.app.api.auth import router as auth_router

app = FastAPI(
    title="ClaimWise AI",
    description=(
        "Explainable Motor Insurance Claim "
        "Verification and Anomaly Detection System"
    ),
    version="1.0.0"
)

# Register authentication routes
app.include_router(auth_router)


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
