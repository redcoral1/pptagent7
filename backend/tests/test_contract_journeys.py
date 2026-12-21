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


@pytest.fixture(scope="module")
def client():
    return TestClient(app)


class TestAuthJourney:
    """Complete authentication journey tests."""

    def test_complete_signup_to_login_journey(self, client: TestClient, db: Session):
        """User can sign up, then log in with those credentials."""
        signup_resp = client.post(
            "/auth/signup",
            json={
                "email": "journey@example.com",
                "password": "JourneyPassword123!",
            },
        )
        assert signup_resp.status_code == 201

        login_resp = client.post(
            "/auth/login",
            json={
                "email": "journey@example.com",
                "password": "JourneyPassword123!",
            },
        )
        assert login_resp.status_code == 200
        data = login_resp.json()
        assert "access_token" in data
        assert data["token_type"] == "Bearer"

    def test_login_refresh_logout_journey(self, client: TestClient, db: Session):
        """User can login, refresh token, and logout."""
        client.post(
            "/auth/signup",
            json={"email": "refresh_journey@example.com", "password": "RefreshJourney123!"},
        )

        login_resp = client.post(
            "/auth/login",
            json={"email": "refresh_journey@example.com", "password": "RefreshJourney123!"},
        )
        assert login_resp.status_code == 200
        refresh_cookie = login_resp.cookies.get("refresh_token")

        client.cookies.set("refresh_token", refresh_cookie)
        refresh_resp = client.post("/auth/refresh")
        assert refresh_resp.status_code == 200
        new_access_token = refresh_resp.json()["access_token"]

        client.cookies.set("refresh_token", refresh_cookie)
        logout_resp = client.post("/auth/logout")
        assert logout_resp.status_code == 204


class TestJobOwnershipIsolation:
    """AC-9: Owner isolation tests."""

    def test_user_cannot_access_other_users_job(self, client: TestClient, db: Session):
        """A user cannot access another user's job."""
        client.post(
            "/auth/signup",
            json={"email": "owner1@example.com", "password": "OwnerPass123!"},
        )
        client.post(
            "/auth/signup",
            json={"email": "owner2@example.com", "password": "OwnerPass123!"},
        )

        login1_resp = client.post(
            "/auth/login",
            json={"email": "owner1@example.com", "password": "OwnerPass123!"},
        )
        token1 = login1_resp.json()["access_token"]

        client.headers.update({"Authorization": f"Bearer {token1}"})
        job_resp = client.post(
            "/api/jobs",
            json={
                "topic": "Test Presentation",
                "objective": "Test objective",
                "audience": "Test audience",
                "intended_use": "Test use",
            },
        )
        assert job_resp.status_code == 201
        job_id = job_resp.json()["id"]

        login2_resp = client.post(
            "/auth/login",
            json={"email": "owner2@example.com", "password": "OwnerPass123!"},
        )
        token2 = login2_resp.json()["access_token"]

        client.headers.update({"Authorization": f"Bearer {token2}"})
        other_job_resp = client.get(f"/api/jobs/{job_id}")
        assert other_job_resp.status_code == 404


class TestHealthEndpoint:
    """Health check endpoint tests."""

    def test_health_returns_ok(self, client: TestClient):
        """Health endpoint returns status ok."""
        response = client.get("/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
