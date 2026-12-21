---
type: Source File
title: backend/app/database.py
description: Creates the PostgreSQL SQLAlchemy engine and session factory, provides a database-session dependency, and configures database behavior.
resource: backend/app/database.py
tags:
- python
- database-connection
role: Database connection
language: python
lines: 114
symbols: 2
source_sha256: 081c65e61de61b21a04b3f41a007c79f7d1b80e8343056c703ba0550a721a939
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Creates the PostgreSQL SQLAlchemy engine and session factory, provides a database-session dependency, and configures database behavior.

# Functions and classes

### `_agentic_coerce_fk_ids` — function · line 49

```
def _agentic_coerce_fk_ids(session, _flush_context, _instances)
```

Before a session flush, takes the session, flush context, and instances and replaces ORM objects assigned to scalar foreign-key columns with their IDs; it returns nothing.

### `get_db` — function · line 79

```
def get_db()
```

Creates a database session, yields it to the caller, and closes it when the caller is done.

# Dependencies

Project files this file uses:

- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)
- [backend/app/agentic_db_schema.py](/files/backend/app/agentic_db_schema.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
