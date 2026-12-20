
from fastapi import FastAPI, Depends

from backend.app.api.auth import router as auth_router
from backend.app.api.vehicles import router as vehicles_router

from backend.app.dependencies import get_current_user
from backend.app.models.user import User
from backend.app.api.policies import router as policies_router
from backend.app.api.claims import router as claims_router


app = FastAPI(
    title="ClaimWise AI",
    description=(
        "Explainable Motor Insurance Claim "
        "Verification and Anomaly Detection System"
    ),
    version="1.0.0"
)


# Register API routers
app.include_router(auth_router)
app.include_router(vehicles_router)
app.include_router(policies_router)
app.include_router(claims_router)

# Home endpoint
@app.get("/")
def home():
    return {
        "project": "ClaimWise AI",
        "message": "Backend is running successfully",
        "status": "active"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ClaimWise AI Backend"
    }


# Get logged-in user's profile
@app.get("/api/auth/me")
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return {
        "user_id": current_user.user_id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role
    }
