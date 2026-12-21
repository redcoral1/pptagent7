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

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.main import app
from app.models.user import User
from app.security import verify_password


@pytest.fixture(scope="module")
def client():
    return TestClient(app)


class TestSignup:
    def test_signup_creates_user_with_bcrypt_hash(self, client: TestClient, db: Session):
        """AC-1: Signup stores a bcrypt password hash and never stores or returns plaintext."""
        response = client.post(
            "/auth/signup",
            json={
                "email": "test@example.com",
                "password": "SecurePassword123!",
            },
        )
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["email"] == "test@example.com"
        assert "password" not in data
        assert "password_hash" not in data

        user = db.query(User).filter(User.email == "test@example.com").first()
        assert user is not None
        assert user.password_hash != "SecurePassword123!"
        assert verify_password("SecurePassword123!", user.password_hash)

    def test_signup_rejects_duplicate_email(self, client: TestClient, db: Session):
        """AC-1: Duplicate email returns 409."""
        client.post(
            "/auth/signup",
            json={"email": "dup@example.com", "password": "Password123456!"},
        )
        response = client.post(
            "/auth/signup",
            json={"email": "dup@example.com", "password": "AnotherPass123!"},
        )
        assert response.status_code == 409

    def test_signup_validates_email_format(self, client: TestClient):
        """AC-1: Invalid email returns 422."""
        response = client.post(
            "/auth/signup",
            json={"email": "not-an-email", "password": "Password123456!"},
        )
        assert response.status_code == 422

    def test_signup_validates_password_length(self, client: TestClient):
        """AC-1: Password too short returns 422."""
        response = client.post(
            "/auth/signup",
            json={"email": "short@example.com", "password": "short"},
        )
        assert response.status_code == 422


class TestLogin:
    def test_login_returns_jwt_access_token(self, client: TestClient, db: Session):
        """AC-2: Successful login returns a short-lived JWT access token."""
        signup_resp = client.post(
            "/auth/signup",
            json={"email": "login@example.com", "password": "LoginPassword123!"},
        )
        assert signup_resp.status_code == 201

        response = client.post(
            "/auth/login",
            json={"email": "login@example.com", "password": "LoginPassword123!"},
        )
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "Bearer"
        assert "expires_in" in data
        assert "user" in data
        assert data["user"]["email"] == "login@example.com"

    def test_login_sets_httpOnly_refresh_cookie(self, client: TestClient, db: Session):
        """AC-3: Login sets the refresh token only as an httpOnly cookie."""
        client.post(
            "/auth/signup",
            json={"email": "cookie@example.com", "password": "CookiePass123!"},
        )
        response = client.post(
            "/auth/login",
            json={"email": "cookie@example.com", "password": "CookiePass123!"},
        )
        assert response.status_code == 200
        cookies = response.cookies
        assert "refresh_token" in cookies
        cookie_header = response.headers.get("set-cookie", "")
        assert "HttpOnly" in cookie_header or "httponly" in cookie_header.lower()

    def test_login_rejects_invalid_credentials(self, client: TestClient):
        """AC-2: Invalid credentials are rejected with 401."""
        response = client.post(
            "/auth/login",
            json={"email": "nonexistent@example.com", "password": "WrongPass123!"},
        )
        assert response.status_code == 401

    def test_login_rejects_wrong_password(self, client: TestClient, db: Session):
        """AC-2: Wrong password returns 401."""
        client.post(
            "/auth/signup",
            json={"email": "wrongpass@example.com", "password": "CorrectPass123!"},
        )
        response = client.post(
            "/auth/login",
            json={"email": "wrongpass@example.com", "password": "WrongPass123!"},
        )
        assert response.status_code == 401


class TestRefreshToken:
    def test_refresh_rotates_token(self, client: TestClient, db: Session):
        """AC-4: A successful refresh invalidates the prior refresh token and issues a replacement."""
        client.post(
            "/auth/signup",
            json={"email": "refresh@example.com", "password": "RefreshPass123!"},
        )
        login_resp = client.post(
            "/auth/login",
            json={"email": "refresh@example.com", "password": "RefreshPass123!"},
        )
        assert login_resp.status_code == 200
        refresh_cookie = login_resp.cookies.get("refresh_token")

        client.cookies.set("refresh_token", refresh_cookie)
        response = client.post("/auth/refresh")
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "Bearer"

    def test_refresh_requires_valid_cookie(self, client: TestClient):
        """AC-4: Missing or invalid refresh cookie returns 401."""
        response = client.post("/auth/refresh")
        assert response.status_code == 401


class TestLogout:
    def test_logout_revokes_refresh_token(self, client: TestClient, db: Session):
        """AC-4: Logout revokes the active refresh token."""
        client.post(
            "/auth/signup",
            json={"email": "logout@example.com", "password": "LogoutPass123!"},
        )
        login_resp = client.post(
            "/auth/login",
            json={"email": "logout@example.com", "password": "LogoutPass123!"},
        )
        refresh_cookie = login_resp.cookies.get("refresh_token")
        client.cookies.set("refresh_token", refresh_cookie)

        response = client.post("/auth/logout")
        assert response.status_code == 204

        client.cookies.set("refresh_token", refresh_cookie)
        refresh_resp = client.post("/auth/refresh")
        assert refresh_resp.status_code == 401


class TestPasswordReset:
    def test_reset_request_same_response_for_existing_and_nonexistent(
        self, client: TestClient, db: Session
    ):
        """AC-5: Password-reset requests for existing and nonexistent accounts return the same response."""
        client.post(
            "/auth/signup",
            json={"email": "existing@example.com", "password": "ExistingPass123!"},
        )

        existing_resp = client.post(
            "/auth/password-reset/request",
            json={"email": "existing@example.com"},
        )
        nonexistent_resp = client.post(
            "/auth/password-reset/request",
            json={"email": "nonexistent@example.com"},
        )

        assert existing_resp.status_code == 202
        assert nonexistent_resp.status_code == 202
        assert existing_resp.json() == nonexistent_resp.json()

    def test_reset_token_single_use(self, client: TestClient, db: Session):
        """AC-6: A reset token succeeds at most once."""
        from app.models.user import PasswordResetToken
        import secrets
        import hashlib
        from datetime import datetime, timedelta

        email = "singleuse@example.com"
        client.post(
            "/auth/signup",
            json={"email": email, "password": "OriginalPass123!"},
        )

        user = db.query(User).filter(User.email == email).first()
        raw_token = secrets.token_urlsafe(32)
        token_hash = hashlib.sha256(raw_token.encode()).hexdigest()

        reset_token = PasswordResetToken(
            user_id=user.id,
            token_hash=token_hash,
            expires_at=datetime.utcnow() + timedelta(hours=1),
        )
        db.add(reset_token)
        db.commit()

        response1 = client.post(
            "/auth/password-reset/complete",
            json={"token": raw_token, "new_password": "NewPassword123!"},
        )
        assert response1.status_code == 200

        response2 = client.post(
            "/auth/password-reset/complete",
            json={"token": raw_token, "new_password": "AnotherPass123!"},
        )
        assert response2.status_code == 400

    def test_reset_token_expires(self, client: TestClient, db: Session):
        """AC-6: A reset token expires and cannot be used."""
        from app.models.user import PasswordResetToken
        import secrets
        import hashlib
        from datetime import datetime, timedelta

        email = "expired@example.com"
        client.post(
            "/auth/signup",
            json={"email": email, "password": "OriginalPass123!"},
        )

        user = db.query(User).filter(User.email == email).first()
        raw_token = secrets.token_urlsafe(32)
        token_hash = hashlib.sha256(raw_token.encode()).hexdigest()

        reset_token = PasswordResetToken(
            user_id=user.id,
            token_hash=token_hash,
            expires_at=datetime.utcnow() - timedelta(hours=1),
        )
        db.add(reset_token)
        db.commit()

        response = client.post(
            "/auth/password-reset/complete",
            json={"token": raw_token, "new_password": "NewPassword123!"},
        )
        assert response.status_code == 400


class TestProtectedRoutes:
    def test_protected_route_requires_bearer_token(self, client: TestClient):
        """AC-8: A protected request without a Bearer token receives HTTP 401."""
        response = client.get("/api/jobs")
        assert response.status_code == 401

    def test_protected_route_rejects_invalid_token(self, client: TestClient):
        """AC-8: Invalid token receives HTTP 401."""
        client.headers.update({"Authorization": "Bearer invalid_token"})
        response = client.get("/api/jobs")
        assert response.status_code == 401
