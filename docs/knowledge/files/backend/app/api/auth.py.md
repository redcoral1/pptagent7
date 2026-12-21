---
type: Source File
title: backend/app/api/auth.py
description: Defines account registration, login, token renewal, logout, and password-reset API routes.
resource: backend/app/api/auth.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 447
symbols: 6
source_sha256: fba257151b38ff83b057bf71a3bcd006946cbefde58f4202c008d604143be2c4
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Defines account registration, login, token renewal, logout, and password-reset API routes.

# Functions and classes

### `signup` — API endpoint · line 69

```
def signup(request: SignupRequest, db: Session=Depends(get_db)) -> UserResponse
```

Handles `POST /auth/signup`, taking a validated signup request and database session, creating a user with a bcrypt-hashed password, and returning the user response.

### `login` — API endpoint · line 117

```
def login(request: LoginRequest, response: Response, db: Session=Depends(get_db)) -> AuthResponse
```

Handles `POST /auth/login`, taking credentials, an HTTP response, and database session, then returning an access-token response and setting a refresh-token cookie when credentials are valid.

### `refresh` — API endpoint · line 194

```
def refresh(request: Request, response: Response, db: Session=Depends(get_db), refresh_token: Optional[str]=Cookie(None)) -> AuthResponse
```

Handles `POST /auth/refresh`, taking the request, response, refresh-token cookie, and database session to rotate the refresh token and return a new authentication response.

### `logout` — API endpoint · line 300

```
def logout(request: Request, response: Response, db: Session=Depends(get_db), refresh_token: Optional[str]=Cookie(None)) -> None
```

Handles the logout endpoint, taking the request's authentication state and database session to end the user's refresh-token session and return a response.

### `request_password_reset` — API endpoint · line 332

```
def request_password_reset(request: PasswordResetRequest, db: Session=Depends(get_db)) -> ResetRequestResponse
```

Handles a password-reset request, taking the submitted email and database session and returning the reset-request response.

### `complete_password_reset` — API endpoint · line 385

```
def complete_password_reset(request: PasswordResetCompleteRequest, db: Session=Depends(get_db)) -> MessageResponse
```

Handles password-reset completion, taking the reset token and new-password request with a database session and returning a message response.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/schemas/auth.py](/files/backend/app/schemas/auth.py.md)
- [backend/app/security.py](/files/backend/app/security.py.md)

Libraries: `logging`, `datetime`, `typing`, `uuid`, `fastapi`, `jose`, `passlib.context`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
