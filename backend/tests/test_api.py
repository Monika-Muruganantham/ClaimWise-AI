
from backend.app.models.audit_log import AuditLog


def test_unauthorized_access(client):
    response = client.get("/api/vehicles/")
    assert response.status_code in (401, 403)


# VEHICLE TESTS

def test_vehicle_creation_and_listing(client, customer_headers):
    response = client.post(
        "/api/vehicles/",
        headers=customer_headers,
        json={
            "registration_number": "TN02CD4567",
            "model": "Honda City"
        }
    )

    assert response.status_code == 201

    listing = client.get(
        "/api/vehicles/",
        headers=customer_headers
    )

    assert listing.status_code == 200
    assert len(listing.json()) == 1


def test_duplicate_vehicle(client, customer_headers):
    payload = {
        "registration_number": "TN03EF7890",
        "model": "Maruti Swift"
    }

    first = client.post(
        "/api/vehicles/",
        headers=customer_headers,
        json=payload
    )

    second = client.post(
        "/api/vehicles/",
        headers=customer_headers,
        json=payload
    )

    assert first.status_code == 201
    assert second.status_code == 409


# POLICY TESTS

def test_policy_creation_and_listing(client, customer_headers, claim_context):
    response = client.get(
        "/api/policies/",
        headers=customer_headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 1

    policy_id = claim_context["policy_id"]

    detail = client.get(
        f"/api/policies/{policy_id}",
        headers=customer_headers
    )

    assert detail.status_code == 200
    assert detail.json()["policy_number"] == "POL-TEST-001"


def test_duplicate_policy_number(client, customer_headers, claim_context):
    response = client.post(
        "/api/policies/",
        headers=customer_headers,
        json={
            "vehicle_id": claim_context["vehicle_id"],
            "policy_number": "POL-TEST-001",
            "start_date": "2025-01-01",
            "end_date": "2025-12-31",
            "coverage_type": "Comprehensive",
            "insured_value": 800000
        }
    )

    assert response.status_code == 409


def test_policy_for_unowned_vehicle(client, customer_headers):
    response = client.post(
        "/api/policies/",
        headers=customer_headers,
        json={
            "vehicle_id": 99999,
            "policy_number": "POL-INVALID",
            "start_date": "2025-01-01",
            "end_date": "2025-12-31",
            "coverage_type": "Comprehensive",
            "insured_value": 500000
        }
    )

    assert response.status_code == 404


# CLAIM TESTS

def test_claim_creation_and_listing(client, customer_headers, claim_context):
    response = client.get(
        "/api/claims/",
        headers=customer_headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 1

    claim_id = claim_context["claim_id"]

    detail = client.get(
        f"/api/claims/{claim_id}",
        headers=customer_headers
    )

    assert detail.status_code == 200
    assert detail.json()["status"] == "submitted"


def test_claim_outside_policy_period(client, customer_headers, claim_context):
    response = client.post(
        "/api/claims/",
        headers=customer_headers,
        json={
            "vehicle_id": claim_context["vehicle_id"],
            "policy_id": claim_context["policy_id"],
            "accident_date": "2026-05-10",
            "accident_location": "Chennai",
            "claim_amount": 50000,
            "description": "Accident outside policy period"
        }
    )

    assert response.status_code == 400


def test_claim_from_another_customer_is_hidden(
    client, customer_headers, claim_context
):
    client.post(
        "/api/auth/register",
        json={
            "name": "Another Customer",
            "email": "another@test.com",
            "password": "AnotherPassword123"
        }
    )

    login = client.post(
        "/api/auth/login",
        json={
            "email": "another@test.com",
            "password": "AnotherPassword123"
        }
    )

    other_headers = {
        "Authorization": f"Bearer {login.json()['access_token']}"
    }

    response = client.get(
        f"/api/claims/{claim_context['claim_id']}",
        headers=other_headers
    )

    assert response.status_code == 404


# DOCUMENT TESTS

def test_document_upload_and_listing(
    client, customer_headers, claim_context, monkeypatch, tmp_path
):
    import hashlib
    import backend.app.api.documents as documents_api

    def fake_save_document(filename, content):
        file_path = tmp_path / filename
        file_path.write_bytes(content)

        return str(file_path), hashlib.sha256(content).hexdigest()

    monkeypatch.setattr(
        documents_api,
        "save_document",
        fake_save_document
    )

    response = client.post(
        "/api/documents/upload",
        headers=customer_headers,
        data={
            "claim_id": str(claim_context["claim_id"]),
            "document_type": "invoice"
        },
        files={
            "file": (
                "invoice.pdf",
                b"Sample test document",
                "application/pdf"
            )
        }
    )

    assert response.status_code == 201
    assert response.json()["file_name"] == "invoice.pdf"

    listing = client.get(
        f"/api/documents/claim/{claim_context['claim_id']}",
        headers=customer_headers
    )

    assert listing.status_code == 200
    assert len(listing.json()) == 1


def test_document_upload_for_invalid_claim(client, customer_headers):
    response = client.post(
        "/api/documents/upload",
        headers=customer_headers,
        data={
            "claim_id": "99999",
            "document_type": "invoice"
        },
        files={
            "file": ("invoice.pdf", b"test", "application/pdf")
        }
    )

    assert response.status_code == 404


# VERIFICATION TESTS

def test_verification_api(client, customer_headers, reviewer_headers, claim_context):
    claim_id = claim_context["claim_id"]

    payload = {
        "claim_id": claim_id,
        "check_type": "policy_validity",
        "result": "passed",
        "explanation": "Policy was active on the accident date."
    }

    # Customer must not create AI findings
    response = client.post(
        "/api/verification/",
        json=payload,
        headers=customer_headers
    )
    assert response.status_code == 403

    # Reviewer can create findings
    response = client.post(
        "/api/verification/",
        json=payload,
        headers=reviewer_headers
    )
    assert response.status_code == 201

    # Customer can view findings for their own claim
    response = client.get(
        f"/api/verification/claim/{claim_id}",
        headers=customer_headers
    )
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_anomaly_api(client, customer_headers, reviewer_headers, claim_context):
    claim_id = claim_context["claim_id"]

    payload = {
        "claim_id": claim_id,
        "anomaly_type": "duplicate_document",
        "severity": "medium",
        "evidence": {
            "similarity_score": 0.94,
            "description": "Similar document detected."
        }
    }

    # Customer must not create anomaly findings
    response = client.post(
        "/api/anomalies/",
        json=payload,
        headers=customer_headers
    )
    assert response.status_code == 403

    # Reviewer can create anomaly findings
    response = client.post(
        "/api/anomalies/",
        json=payload,
        headers=reviewer_headers
    )
    assert response.status_code == 201

    # Customer can view findings for their own claim
    response = client.get(
        f"/api/anomalies/claim/{claim_id}",
        headers=customer_headers
    )
    assert response.status_code == 200
    assert len(response.json()) == 1



# REVIEWER ACTION TESTS

def test_customer_cannot_submit_reviewer_action(
    client, customer_headers, claim_context
):
    response = client.post(
        "/api/reviewer-actions/",
        headers=customer_headers,
        json={
            "claim_id": claim_context["claim_id"],
            "action": "approved",
            "notes": "Test action"
        }
    )

    assert response.status_code == 403


def test_reviewer_can_record_action(
    client, reviewer_headers, claim_context
):
    response = client.post(
        "/api/reviewer-actions/",
        headers=reviewer_headers,
        json={
            "claim_id": claim_context["claim_id"],
            "action": "needs_more_information",
            "notes": "Please provide repair estimate."
        }
    )

    assert response.status_code == 201

    listing = client.get(
        f"/api/reviewer-actions/claim/{claim_context['claim_id']}",
        headers=reviewer_headers
    )

    assert listing.status_code == 200
    assert len(listing.json()) == 1


# AUDIT LOG TESTS

def test_reviewer_can_view_audit_logs(
    client, test_db, reviewer_headers, claim_context
):
    log = AuditLog(
        claim_id=claim_context["claim_id"],
        event="Claim submitted"
    )

    test_db.add(log)
    test_db.commit()

    response = client.get(
        f"/api/audit-logs/claim/{claim_context['claim_id']}",
        headers=reviewer_headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["event"] == "Claim submitted"


def test_customer_cannot_view_audit_logs(
    client, customer_headers, claim_context
):
    response = client.get(
        f"/api/audit-logs/claim/{claim_context['claim_id']}",
        headers=customer_headers
    )

    assert response.status_code == 403
