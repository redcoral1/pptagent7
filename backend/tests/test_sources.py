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
import io

from app.main import app


@pytest.fixture(scope="module")
def client():
    return TestClient(app)


@pytest.fixture
def auth_headers(client: TestClient, db: Session):
    """Create a user and return auth headers."""
    email = "sourceuser@example.com"
    password = "SourceUserPass123!"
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


@pytest.fixture
def job_id(client: TestClient, auth_headers: dict):
    """Create a job and return its ID."""
    response = client.post(
        "/api/jobs",
        headers=auth_headers,
        json={
            "topic": "Source Test Job",
            "objective": "Test",
            "audience": "Test",
            "intended_use": "Test",
        },
    )
    return response.json()["id"]


class TestSourceUpload:
    def test_upload_source_file(self, client: TestClient, auth_headers: dict, job_id: str):
        """Upload a source file to a job."""
        file_content = b"Test document content"
        files = {"file": ("test.txt", io.BytesIO(file_content), "text/plain")}

        response = client.post(
            f"/api/jobs/{job_id}/sources",
            headers=auth_headers,
            files=files,
        )
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["original_filename"] == "test.txt"
        assert data["validation_status"] in ["pending", "accepted"]

    def test_upload_requires_auth(self, client: TestClient, job_id: str):
        """AC-8: Upload requires authentication."""
        file_content = b"Test content"
        files = {"file": ("test.txt", io.BytesIO(file_content), "text/plain")}

        response = client.post(
            f"/api/jobs/{job_id}/sources",
            files=files,
        )
        assert response.status_code == 401

    def test_upload_to_nonexistent_job_returns_404(
        self, client: TestClient, auth_headers: dict
    ):
        """Upload to nonexistent job returns 404."""
        import uuid

        file_content = b"Test content"
        files = {"file": ("test.txt", io.BytesIO(file_content), "text/plain")}

        response = client.post(
            f"/api/jobs/{uuid.uuid4()}/sources",
            headers=auth_headers,
            files=files,
        )
        assert response.status_code == 404

    def test_upload_validates_file_type(self, client: TestClient, auth_headers: dict, job_id: str):
        """AC-12: Unsupported file type returns 415."""
        file_content = b"Test content"
        files = {"file": ("test.xyz", io.BytesIO(file_content), "application/octet-stream")}

        response = client.post(
            f"/api/jobs/{job_id}/sources",
            headers=auth_headers,
            files=files,
        )
        assert response.status_code == 415


class TestFactReview:
    def test_get_facts_for_job(self, client: TestClient, auth_headers: dict, job_id: str):
        """Get extracted facts for a job."""
        response = client.get(
            f"/api/jobs/{job_id}/facts",
            headers=auth_headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert "items" in data

    def test_get_facts_requires_auth(self, client: TestClient, job_id: str):
        """AC-8: Facts endpoint requires authentication."""
        response = client.get(f"/api/jobs/{job_id}/facts")
        assert response.status_code == 401

    def test_get_facts_nonexistent_job_returns_404(
        self, client: TestClient, auth_headers: dict
    ):
        """Get facts for nonexistent job returns 404."""
        import uuid

        response = client.get(
            f"/api/jobs/{uuid.uuid4()}/facts",
            headers=auth_headers,
        )
        assert response.status_code == 404


class TestTemplateProfile:
    def test_get_template_profile(self, client: TestClient, auth_headers: dict, job_id: str):
        """Get template profile for a job."""
        response = client.get(
            f"/api/jobs/{job_id}/template-profile",
            headers=auth_headers,
        )
        assert response.status_code in [200, 404]

    def test_get_template_profile_requires_auth(self, client: TestClient, job_id: str):
        """AC-8: Template profile requires authentication."""
        response = client.get(f"/api/jobs/{job_id}/template-profile")
        assert response.status_code == 401


class TestStoryline:
    def test_get_storyline(self, client: TestClient, auth_headers: dict, job_id: str):
        """Get storyline for a job."""
        response = client.get(
            f"/api/jobs/{job_id}/storyline",
            headers=auth_headers,
        )
        assert response.status_code in [200, 404]

    def test_get_storyline_requires_auth(self, client: TestClient, job_id: str):
        """AC-8: Storyline requires authentication."""
        response = client.get(f"/api/jobs/{job_id}/storyline")
        assert response.status_code == 401
