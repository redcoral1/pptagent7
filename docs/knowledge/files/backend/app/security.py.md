---
type: Source File
title: backend/app/security.py
description: This module implements JWT access-token creation and verification, password and refresh-token utilities, and FastAPI dependencies for authenticated users and roles.
resource: backend/app/security.py
tags:
- python
- python-module
role: Python module
language: python
lines: 230
symbols: 10
source_sha256: 023cad220221971cac156e8bb8efef2191cc2ea64f74eff55a4762c450945d66
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

This module implements JWT access-token creation and verification, password and refresh-token utilities, and FastAPI dependencies for authenticated users and roles.

# Functions and classes

### `get_jwt_secret` — function · line 42

```
def get_jwt_secret() -> str
```

get_jwt_secret takes no arguments and returns the JWT signing secret from the secrets manager, or raises an HTTP 503 error if it is not configured.

### `create_access_token` — function · line 54

```
def create_access_token(data: dict, expires_delta: Optional[timedelta]=None) -> str
```

create_access_token takes a payload dictionary and an optional expiry duration, adds an expiration, and returns an HS256-signed JWT string.

### `verify_token` — function · line 79

```
def verify_token(token: str) -> Optional[dict]
```

verify_token takes a JWT string and returns its decoded payload when verification succeeds or None when JWT decoding fails.

### `generate_refresh_token` — function · line 97

```
def generate_refresh_token() -> str
```

generate_refresh_token takes no arguments and returns a cryptographically generated URL-safe refresh-token string.

### `hash_token` — function · line 106

```
def hash_token(token: str) -> str
```

hash_token takes a token string and returns its SHA-256 digest as hexadecimal text.

### `verify_password` — function · line 118

```
def verify_password(plain_password: str, hashed_password: str) -> bool
```

verify_password takes a plaintext password and a stored hash and returns whether the password matches the hash using bcrypt verification.

### `get_current_user` — function · line 134

```
def get_current_user(credentials: HTTPAuthorizationCredentials=Depends(security), db: Session=Depends(get_db)) -> User
```

get_current_user takes Bearer credentials and a database session through FastAPI dependencies, and returns the database User matching the verified token subject or raises HTTP 401 if the token or user is invalid.

### `get_current_active_user` — function · line 175

```
def get_current_active_user(current_user: User=Depends(get_current_user)) -> User
```

get_current_active_user takes the current User through a FastAPI dependency and returns that same user.

### `require_role` — function · line 192

```
def require_role(role: str)
```

require_role takes a required role string and returns a dependency that returns the current user when the user has that role or the admin role, otherwise raising HTTP 403.

### `require_admin` — function · line 212

```
def require_admin(current_user: User=Depends(get_current_user)) -> User
```

require_admin takes the current user through a FastAPI dependency and enforces the admin role.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)

Libraries: `hashlib`, `logging`, `secrets`, `datetime`, `typing`, `fastapi`, `fastapi.security`, `jose`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
