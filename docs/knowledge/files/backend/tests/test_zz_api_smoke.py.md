---
type: Source File
title: backend/tests/test_zz_api_smoke.py
description: Smoke-tests app import and parameterless `/api` GET routes against the test app while blocking external network access.
resource: backend/tests/test_zz_api_smoke.py
tags:
- python
- tests
role: Tests
language: python
lines: 111
symbols: 8
source_sha256: de1ab3010480ae5ea87be0d5dc4a12f60431dee1bf992e4ba1ac5a308d353cfe
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Smoke-tests app import and parameterless `/api` GET routes against the test app while blocking external network access.

# Functions and classes

### `_app` — function · line 22

```
def _app()
```

Takes no inputs and returns the `app` object imported from `app.main`.

### `_routes` — function · line 26

```
def _routes()
```

Takes no inputs and returns sorted paths for `/api` GET routes that have no path parameters, using the OpenAPI schema or a routes fallback.

### `_environment_limit` — function · line 45

```
def _environment_limit(error)
```

Takes an exception, follows its cause and context chain, and returns a skip-reason string for external-service or PostgreSQL-only failures, or an empty string otherwise.

### `_offline_connect` — function · line 58

```
def _offline_connect(real)
```

Takes the real socket connect function and returns a wrapper that permits Unix-socket connections but raises an offline-network error for other connections.

### `_blocked_lookup` — function · line 66

```
def _blocked_lookup(*_args, **_kwargs)
```

Takes any arguments and raises an offline-network error instead of performing a hostname lookup.

### `smoke_client` — function · line 71

```
def smoke_client()
```

The module-scoped pytest fixture takes no inputs and yields a TestClient for the app when its database uses SQLite, with network connections blocked during the test client lifespan; it skips for other database dialects.

### `test_the_app_imports` — function · line 90

```
def test_the_app_imports()
```

Takes no inputs and imports the application through `_app`, failing if the app cannot be imported.

### `test_get_route_answers_without_a_server_error` — function · line 95

```
def test_get_route_answers_without_a_server_error(smoke_client, path)
```

Takes the smoke client and a parameterized route path, requests that GET endpoint, skips quarantined or environment-limited failures, and asserts the response status is below 500.

# Dependencies

Libraries: `importlib`, `socket`, `pytest`

# Related

- [Architecture overview](/architecture.md)
