---
type: Source File
title: backend/app/schemas/auth.py
description: Defines Pydantic request and response schemas for account signup, login, user data, authentication, password resets, messages, and errors.
resource: backend/app/schemas/auth.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 144
symbols: 14
source_sha256: 8bbe634b30d6270036f54c8dd2da01045a5aae5ceb99bfba9f727e2ec4d86db6
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Defines Pydantic request and response schemas for account signup, login, user data, authentication, password resets, messages, and errors.

# Functions and classes

### `_agentic_lenient_value` — function · line 13

```
def _agentic_lenient_value(cls, name, value)
```

Takes a schema class, field name, and value and converts selected database value types to the declared field type where possible, returning the original value when no conversion applies or conversion fails.

### `SignupRequest` — class · line 60

```
class SignupRequest(BaseModel)
```

Validates a signup email and password, requiring a password of 12–128 characters, and returns a validated request model.

### `LoginRequest` — class · line 67

```
class LoginRequest(BaseModel)
```

Validates a login email and non-empty password and returns a validated request model.

### `UserResponse` — class · line 74

```
class UserResponse(BaseModel)
```

Validates or serializes a user's UUID, email, role, and creation time into a response model.

#### `UserResponse._agentic_lenient` — method · line 85

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding user response field.

### `AuthResponse` — class · line 89

```
class AuthResponse(BaseModel)
```

Validates or serializes an access token, bearer token type, expiry duration, and user response.

#### `AuthResponse._agentic_lenient` — method · line 99

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding authentication response field.

### `PasswordResetRequest` — class · line 103

```
class PasswordResetRequest(BaseModel)
```

Validates the email address submitted to request a password reset.

### `PasswordResetCompleteRequest` — class · line 109

```
class PasswordResetCompleteRequest(BaseModel)
```

Validates a password-reset token and a new password of 12–128 characters.

### `ResetRequestResponse` — class · line 116

```
class ResetRequestResponse(BaseModel)
```

Defines the response schema for a password-reset request, including its message and delivery availability or note.

#### `ResetRequestResponse._agentic_lenient` — method · line 125

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding reset-request response field.

### `MessageResponse` — class · line 129

```
class MessageResponse(BaseModel)
```

Defines a response containing a message string.

#### `MessageResponse._agentic_lenient` — method · line 136

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding message response field.

### `ErrorResponse` — class · line 140

```
class ErrorResponse(BaseModel)
```

Defines an error response containing a required detail string.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`, `uuid`

# Related

- [Architecture overview](/architecture.md)
