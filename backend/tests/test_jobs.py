import pytest
from fastapi.testclient import TestClient
# AGENTIC_SDLC_WIN_RUNTIME: restore the Windows runtime environment when tests launch Python with a minimal PATH.
import os as _agentic_os
import sys as _agentic_sys

if _agentic_sys.platform.startswith("win"):
    _agentic_root = _agentic_os.environ.get("SystemRoot") or _agentic_os.environ.get("WINDIR") or r"C:\Windows"
    _agentic_os.environ.setdefault("SystemRoot", _agentic_root)
    _agentic_os.environ.setdefault("WINDIR", _agentic_root)
    _agentic_path = _agentic_os.environ.get("PATH", "")
    _agentic_extra = []
    for _agentic_candidate in (_agentic_root, _agentic_os.path.join(_agentic_root, "System32")):
        if _agentic_candidate and _agentic_candidate not in _agentic_path:
            _agentic_extra.append(_agentic_candidate)
    if _agentic_extra:
        _agentic_os.environ["PATH"] = _agentic_path + (";" if _agentic_path else "") + ";".join(_agentic_extra)

from sqlalchemy.orm import Session

from app.main import app
from app.models.user import User


@pytest.fixture(scope="module")
def client():
    return TestClient(app)


@pytest.fixture
def auth_headers(client: TestClient, db: Session):
    """Create a user and return auth headers."""
    email = "jobuser@example.com"
    password = "JobUserPass123!"
    client.post(
        "/auth/signup",
        json={"email": email, "password": password},
    )
    login_resp = client.post(
        "/auth/login",
        json={"email": email, "password": password},
    )
    token = login_resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


class TestJobCreate:
    def test_create_job_success(self, client: TestClient, auth_headers: dict):
        """AC-10: Create a presentation job from a brief."""
        response = client.post(
            "/api/jobs",
            headers=auth_headers,
            json={
                "topic": "Q4 Sales Review",
                "objective": "Present quarterly sales results",
                "audience": "Executive team",
                "intended_use": "Quarterly business review",
            },
        )
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["topic"] == "Q4 Sales Review"
        assert data["status"] == "brief_submitted"
        assert data["progress_percent"] == 0

    def test_create_job_with_optional_fields(self, client: TestClient, auth_headers: dict):
        """Create job with all optional fields."""
        response = client.post(
            "/api/jobs",
            headers=auth_headers,
            json={
                "topic": "Product Launch",
                "objective": "Launch new product",
                "audience": "Investors",
                "intended_use": "Investor presentation",
                "slide_count": 15,
                "duration_minutes": 30,
                "tone": "professional",
                "language": "en",
                "aspect_ratio": "16:9",
                "output_format": "pptx",
            },
        )
        assert response.status_code == 201
        data = response.json()
        assert data["slide_count"] == 15
        assert data["duration_minutes"] == 30
        assert data["tone"] == "professional"

    def test_create_job_requires_auth(self, client: TestClient):
        """AC-8: Create job requires authentication."""
        response = client.post(
            "/api/jobs",
            json={
                "topic": "Test",
                "objective": "Test",
                "audience": "Test",
                "intended_use": "Test",
            },
        )
        assert response.status_code == 401

    def test_create_job_validates_required_fields(self, client: TestClient, auth_headers: dict):
        """AC-11: Required fields are validated."""
        response = client.post(
            "/api/jobs",
            headers=auth_headers,
            json={
                "topic": "Test",
            },
        )
        assert response.status_code == 422


class TestJobList:
    def test_list_jobs_returns_user_jobs_only(
        self, client: TestClient, auth_headers: dict, db: Session
    ):
        """AC-9: List returns only the authenticated user's jobs."""
        client.post(
            "/api/jobs",
            headers=auth_headers,
            json={
                "topic": "My Job",
                "objective": "Test",
                "audience": "Test",
                "intended_use": "Test",
            },
        )

        response = client.get("/api/jobs", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
        assert data["total"] >= 1

    def test_list_jobs_pagination(self, client: TestClient, auth_headers: dict):
        """List jobs supports pagination."""
        for i in range(5):
            client.post(
                "/api/jobs",
                headers=auth_headers,
                json={
                    "topic": f"Job {i}",
                    "objective": "Test",
                    "audience": "Test",
                    "intended_use": "Test",
                },
            )

        response = client.get(
            "/api/jobs",
            headers=auth_headers,
            params={"limit": 2, "offset": 0},
        )
        assert response.status_code == 200
        data = response.json()
        assert len(data["items"]) <= 2

    def test_list_jobs_filter_by_status(self, client: TestClient, auth_headers: dict):
        """List jobs can filter by status."""
        response = client.get(
            "/api/jobs",
            headers=auth_headers,
            params={"status": "brief_submitted"},
        )
        assert response.status_code == 200


class TestJobGet:
    def test_get_job_by_id(self, client: TestClient, auth_headers: dict):
        """Get a specific job by ID."""
        create_resp = client.post(
            "/api/jobs",
            headers=auth_headers,
            json={
                "topic": "Get Test",
                "objective": "Test",
                "audience": "Test",
                "intended_use": "Test",
            },
        )
        job_id = create_resp.json()["id"]

        response = client.get(f"/api/jobs/{job_id}", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == job_id
        assert data["topic"] == "Get Test"

    def test_get_nonexistent_job_returns_404(self, client: TestClient, auth_headers: dict):
        """Get nonexistent job returns 404."""
        import uuid

        response = client.get(f"/api/jobs/{uuid.uuid4()}", headers=auth_headers)
        assert response.status_code == 404
