---
type: Source File
title: backend/tests/test_contract_journeys.py
description: Tests authentication journeys, job-owner isolation, and the API health endpoint using FastAPI's test client.
resource: backend/tests/test_contract_journeys.py
tags:
- python
- tests
role: Tests
language: python
lines: 132
symbols: 8
source_sha256: 7f9af3f94e40640bc6e43d427c947dafbf715fbe671834774ea5c414a3538dcc
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Tests authentication journeys, job-owner isolation, and the API health endpoint using FastAPI's test client.

# Functions and classes

### `client` — function · line 25

```
def client()
```

The module-scoped pytest fixture takes no inputs and returns a TestClient for the application.

### `TestAuthJourney` — class · line 29

```
class TestAuthJourney
```

Groups tests that exercise signup, login, token refresh, and logout flows.

#### `TestAuthJourney.test_complete_signup_to_login_journey` — method · line 32

```
def test_complete_signup_to_login_journey(self, client: TestClient, db: Session)
```

Takes the test client and database fixture, signs up and logs in a user through `/auth/signup` and `/auth/login`, and asserts successful responses and a Bearer access token.

#### `TestAuthJourney.test_login_refresh_logout_journey` — method · line 55

```
def test_login_refresh_logout_journey(self, client: TestClient, db: Session)
```

Takes the test client and database fixture, signs up and logs in a user, then refreshes and logs out using the refresh-token cookie, asserting successful refresh and a 204 logout response.

### `TestJobOwnershipIsolation` — class · line 79

```
class TestJobOwnershipIsolation
```

Groups tests that check users cannot access jobs owned by other users.

#### `TestJobOwnershipIsolation.test_user_cannot_access_other_users_job` — method · line 82

```
def test_user_cannot_access_other_users_job(self, client: TestClient, db: Session)
```

Takes the test client and database fixture, creates a job as one user, then requests it as another user and asserts the response is 404.

### `TestHealthEndpoint` — class · line 123

```
class TestHealthEndpoint
```

Groups tests for the API health check.

#### `TestHealthEndpoint.test_health_returns_ok` — method · line 126

```
def test_health_returns_ok(self, client: TestClient)
```

Takes the test client, requests `/api/health`, and asserts a 200 response with status `ok`.

# Dependencies

Project files this file uses:

- [backend/app/main.py](/files/backend/app/main.py.md)

Libraries: `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
