---
type: Source File
title: backend/tests/test_auth.py
description: This file tests the authentication API’s signup, login, refresh-token, logout, password-reset, and protected-route behavior.
resource: backend/tests/test_auth.py
tags:
- python
- tests
role: Tests
language: python
lines: 293
symbols: 23
source_sha256: 9a6decea4b68c1a2b6c3b6846c7271251d7152f28e3bdcbf9e1a6fb0da80da46
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

This file tests the authentication API’s signup, login, refresh-token, logout, password-reset, and protected-route behavior.

# Functions and classes

### `client` — function · line 28

```
def client()
```

The module-scoped client fixture takes no arguments and returns a FastAPI TestClient for the application.

### `TestSignup` — class · line 32

```
class TestSignup
```

TestSignup groups tests for signup validation, duplicate emails, and password-hash handling.

#### `TestSignup.test_signup_creates_user_with_bcrypt_hash` — method · line 33

```
def test_signup_creates_user_with_bcrypt_hash(self, client: TestClient, db: Session)
```

This test takes the API client and database session, posts signup details to /auth/signup, and checks that the response omits passwords and the stored password is a verifiable bcrypt hash.

#### `TestSignup.test_signup_rejects_duplicate_email` — method · line 54

```
def test_signup_rejects_duplicate_email(self, client: TestClient, db: Session)
```

This test takes the API client and database session, submits the same email to /auth/signup twice, and checks that the duplicate request returns 409.

#### `TestSignup.test_signup_validates_email_format` — method · line 66

```
def test_signup_validates_email_format(self, client: TestClient)
```

This test takes the API client, submits an invalid email to /auth/signup, and checks that the response returns 422.

#### `TestSignup.test_signup_validates_password_length` — method · line 74

```
def test_signup_validates_password_length(self, client: TestClient)
```

This test takes the API client, submits a too-short password to /auth/signup, and checks that the response returns 422.

### `TestLogin` — class · line 83

```
class TestLogin
```

TestLogin groups tests for successful login responses, refresh cookies, and rejected credentials.

#### `TestLogin.test_login_returns_jwt_access_token` — method · line 84

```
def test_login_returns_jwt_access_token(self, client: TestClient, db: Session)
```

This test takes the API client and database session, signs up and logs in a user through /auth/signup and /auth/login, and checks for an access token, Bearer token type, expiry, and user email in the response.

#### `TestLogin.test_login_sets_httpOnly_refresh_cookie` — method · line 104

```
def test_login_sets_httpOnly_refresh_cookie(self, client: TestClient, db: Session)
```

This test takes the API client and database session, signs up and logs in a user, and checks that /auth/login sets a refresh_token cookie with the HttpOnly attribute.

#### `TestLogin.test_login_rejects_invalid_credentials` — method · line 120

```
def test_login_rejects_invalid_credentials(self, client: TestClient)
```

This test takes the API client, attempts /auth/login with an unknown email, and checks that the response returns 401.

#### `TestLogin.test_login_rejects_wrong_password` — method · line 128

```
def test_login_rejects_wrong_password(self, client: TestClient, db: Session)
```

This test takes the API client and database session, signs up a user and logs in with the wrong password, and checks that the response returns 401.

### `TestRefreshToken` — class · line 141

```
class TestRefreshToken
```

TestRefreshToken groups tests for refresh-token rotation and cookie validation.

#### `TestRefreshToken.test_refresh_rotates_token` — method · line 142

```
def test_refresh_rotates_token(self, client: TestClient, db: Session)
```

This test takes the API client and database session, logs in and exercises the refresh endpoint, and checks that a successful refresh invalidates the previous refresh token and issues a replacement.

#### `TestRefreshToken.test_refresh_requires_valid_cookie` — method · line 162

```
def test_refresh_requires_valid_cookie(self, client: TestClient)
```

This test takes the API client and checks that the refresh endpoint rejects a missing or invalid refresh-token cookie.

### `TestLogout` — class · line 168

```
class TestLogout
```

TestLogout groups tests for refresh-token revocation on logout.

#### `TestLogout.test_logout_revokes_refresh_token` — method · line 169

```
def test_logout_revokes_refresh_token(self, client: TestClient, db: Session)
```

This test takes the API client and database session, logs in and logs out a user, and checks that the refresh token is revoked.

### `TestPasswordReset` — class · line 190

```
class TestPasswordReset
```

TestPasswordReset groups tests for password-reset response consistency, one-time token use, and expiry.

#### `TestPasswordReset.test_reset_request_same_response_for_existing_and_nonexistent` — method · line 191

```
def test_reset_request_same_response_for_existing_and_nonexistent(self, client: TestClient, db: Session)
```

This test takes the API client and checks that password-reset requests return the same response for an existing email and a nonexistent email.

#### `TestPasswordReset.test_reset_token_single_use` — method · line 213

```
def test_reset_token_single_use(self, client: TestClient, db: Session)
```

This test takes the API client and checks that a password-reset token cannot be used more than once.

#### `TestPasswordReset.test_reset_token_expires` — method · line 250

```
def test_reset_token_expires(self, client: TestClient, db: Session)
```

This test takes the API client and checks that an expired password-reset token is rejected.

### `TestProtectedRoutes` — class · line 282

```
class TestProtectedRoutes
```

TestProtectedRoutes groups tests for authentication requirements on protected routes.

#### `TestProtectedRoutes.test_protected_route_requires_bearer_token` — method · line 283

```
def test_protected_route_requires_bearer_token(self, client: TestClient)
```

This test takes the API client and checks that a protected route rejects a request without a Bearer token.

#### `TestProtectedRoutes.test_protected_route_rejects_invalid_token` — method · line 288

```
def test_protected_route_rejects_invalid_token(self, client: TestClient)
```

This test takes the API client and checks that a protected route rejects an invalid Bearer token.

# Dependencies

Project files this file uses:

- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/security.py](/files/backend/app/security.py.md)

Libraries: `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
