---
type: Source File
title: backend/tests/conftest.py
description: This file configures backend pytest application and database fixtures, test-database preparation, and optional per-test time limits.
resource: backend/tests/conftest.py
tags:
- python
- tests
role: Tests
language: python
lines: 277
symbols: 17
source_sha256: 0d44e3761e4159d499eb73b139b480e87d380c5c11d71acc817378076d496790
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

This file configures backend pytest application and database fixtures, test-database preparation, and optional per-test time limits.

# Functions and classes

### `_require_app` — function · line 63

```
def _require_app()
```

_require_app takes no arguments and returns the imported FastAPI application or raises an error describing why app.main could not be imported.

### `_postgres_length_checks` — function · line 69

```
def _postgres_length_checks()
```

_postgres_length_checks takes no arguments and adds SQL CHECK constraints to string columns with declared lengths so SQLite tests can catch values that would exceed those lengths.

### `_fresh_tables` — function · line 91

```
def _fresh_tables()
```

_fresh_tables takes no arguments and, when the configured engine uses SQLite, attempts to drop and recreate the application’s metadata tables.

### `_TestTimeout` — class · line 117

```
class _TestTimeout(Exception)
```

_TestTimeout is the exception raised when a configured test phase exceeds its time limit.

### `_time_limited` — function · line 121

```
def _time_limited(phase)
```

_time_limited takes a phase name and returns a pytest hook wrapper that applies the configured timeout to that phase when supported.

### `_sqlite_file` — function · line 162

```
def _sqlite_file()
```

_sqlite_file takes no arguments and returns the configured file-backed SQLite database path, or None when the engine is not using a resettable SQLite file.

### `_copy_sqlite` — function · line 172

```
def _copy_sqlite(source, target)
```

_copy_sqlite is a helper for copying the SQLite database file used by the test harness.

### `_agentic_startup_state` — function · line 187

```
def _agentic_startup_state(tmp_path_factory)
```

_agentic_startup_state records or manages application startup state for the test harness.

### `_agentic_fresh_tables` — function · line 222

```
def _agentic_fresh_tables()
```

_agentic_fresh_tables manages fresh-table setup for the test harness.

### `_client` — function · line 233

```
def _client()
```

_client is an internal fixture helper for creating a TestClient with application startup.

### `client` — function · line 241

```
def client()
```

The client fixture returns a TestClient for the application with startup enabled.

### `test_client` — function · line 246

```
def test_client()
```

The test_client fixture provides the test client under the alternate fixture name.

### `_session` — function · line 250

```
def _session()
```

_session is an internal fixture helper that creates a database session from the application’s SessionLocal.

### `db` — function · line 261

```
def db()
```

The db fixture provides a database session from the application’s SessionLocal for a test.

### `db_session` — function · line 266

```
def db_session()
```

The db_session fixture provides the test database session under an alternate fixture name.

### `session` — function · line 271

```
def session()
```

The session fixture provides the test database session under an alternate fixture name.

### `override_get_db` — function · line 275

```
def override_get_db()
```

override_get_db provides or configures the database dependency override used by tests.

# Dependencies

Libraries: `importlib`, `os`, `signal`, `sys`, `threading`, `pathlib`, `pytest`

# Related

- [Architecture overview](/architecture.md)
