
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from backend.app.main import app
from backend.app.database import Base, get_db
from backend.app.models.user import User
from backend.app.services.auth_service import hash_password, create_access_token


@pytest.fixture
def test_engine(tmp_path):
    database_path = tmp_path / "test_claimwise.db"

    engine = create_engine(
        f"sqlite:///{database_path}",
        connect_args={"check_same_thread": False}
    )

    Base.metadata.create_all(bind=engine)

    yield engine

    Base.metadata.drop_all(bind=engine)
    engine.dispose()


@pytest.fixture
def test_db(test_engine):
    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine
    )

    db = TestingSessionLocal()

    yield db

    db.close()


@pytest.fixture
def client(test_engine):
    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine
    )

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
def customer_headers(client):
    client.post(
        "/api/auth/register",
        json={
            "name": "Test Customer",
            "email": "customer@test.com",
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "customer@test.com",
            "password": "TestPassword123"
        }
    )

    return {
        "Authorization": f"Bearer {response.json()['access_token']}"
    }


@pytest.fixture
def reviewer_headers(test_db):
    reviewer = User(
        name="Test Reviewer",
        email="reviewer@test.com",
        password_hash=hash_password("ReviewerPassword123"),
        role="reviewer"
    )

    test_db.add(reviewer)
    test_db.commit()
    test_db.refresh(reviewer)

    token = create_access_token(
        user_id=reviewer.user_id,
        role=reviewer.role
    )

    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def claim_context(client, customer_headers):
    vehicle = client.post(
        "/api/vehicles/",
        headers=customer_headers,
        json={
            "registration_number": "TN01AB1234",
            "model": "Hyundai i20"
        }
    )
    assert vehicle.status_code == 201

    vehicle_id = vehicle.json()["vehicle_id"]

    policy = client.post(
        "/api/policies/",
        headers=customer_headers,
        json={
            "vehicle_id": vehicle_id,
            "policy_number": "POL-TEST-001",
            "start_date": "2025-01-01",
            "end_date": "2025-12-31",
            "coverage_type": "Comprehensive",
            "insured_value": 800000
        }
    )
    assert policy.status_code == 201

    policy_id = policy.json()["policy_id"]

    claim = client.post(
        "/api/claims/",
        headers=customer_headers,
        json={
            "vehicle_id": vehicle_id,
            "policy_id": policy_id,
            "accident_date": "2025-05-10",
            "accident_location": "Chennai",
            "claim_amount": 50000,
            "description": "Minor vehicle accident"
        }
    )
    assert claim.status_code == 201

    return {
        "vehicle_id": vehicle_id,
        "policy_id": policy_id,
        "claim_id": claim.json()["claim_id"]
    }
