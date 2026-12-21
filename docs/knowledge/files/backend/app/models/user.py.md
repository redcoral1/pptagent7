---
type: Source File
title: backend/app/models/user.py
description: Defines the SQLAlchemy models for user accounts, refresh-token sessions, and password-reset tokens.
resource: backend/app/models/user.py
tags:
- python
- database-models
role: Database models
language: python
lines: 73
symbols: 3
source_sha256: 68e3b9706141b659f55fa587b42963c458cbfceabb5423977af30b8a8d84fb3b
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Defines the SQLAlchemy models for user accounts, refresh-token sessions, and password-reset tokens.

# Functions and classes

### `User` — class · line 28

```
class User(Base)
```

Maps the `deckforge_users` table, storing each account’s UUID, email, password hash, role, and timestamps, with relationships to its tokens and presentation jobs.

### `RefreshToken` — class · line 45

```
class RefreshToken(Base)
```

Maps the `deckforge_refresh_tokens` table, storing a user’s hashed refresh token, expiry, revocation time, and creation time, with a relationship to its user.

### `PasswordResetToken` — class · line 60

```
class PasswordResetToken(Base)
```

Maps the `deckforge_password_reset_tokens` table, storing a user’s hashed reset token, expiry, use time, and creation time, with a relationship to its user.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
