---
type: Source File
title: backend/app/main.py
description: Configures the FastAPI application, initializes database schema and startup data, and serves health checks and the frontend when available.
resource: backend/app/main.py
tags:
- python
- application-entry-point
role: Application entry point
language: python
lines: 948
symbols: 33
source_sha256: 83296ac00fb0a59852228ea3d64e7f404556ca6e4736b1b7dd369be1523bfc9f
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Configures the FastAPI application, initializes database schema and startup data, and serves health checks and the frontend when available.

# Functions and classes

### `_agentic_unify_metadata` — function · line 31

```
def _agentic_unify_metadata()
```

Finds SQLAlchemy metadata objects in loaded `app` modules and copies tables missing from `Base.metadata` into it.

### `_agentic_type_family` — function · line 58

```
def _agentic_type_family(_type)
```

Takes a SQLAlchemy column type and returns a broad family label such as `uuid`, `integer`, or `text`.

### `_agentic_key_type_mismatches` — function · line 73

```
def _agentic_key_type_mismatches(_tables)
```

Takes SQLAlchemy tables and returns descriptions of foreign-key columns whose type families differ from their referenced columns.

### `_agentic_drop_drifted_tables` — function · line 89

```
def _agentic_drop_drifted_tables(_log, _tables)
```

In a PostgreSQL QA run, takes a logger and tables, then drops existing tables whose primary-key or foreign-key types differ from the model definitions; otherwise it does nothing.

### `_agentic_create_each` — function · line 124

```
def _agentic_create_each(_log, _tables)
```

Takes a logger and SQLAlchemy tables, tries to create them together, then attempts individual creation and logs failures if the batch fails.

### `_agentic_create_tables_safely` — function · line 158

```
def _agentic_create_tables_safely()
```

Takes no arguments and creates the application's registered database tables using the safe table-creation helpers.

### `_ensure_additive_schema_updates` — function · line 203

```
def _ensure_additive_schema_updates()
```

Takes no arguments and applies additive database schema updates without removing existing schema.

### `_agentic_additive_schema_updates_unsafe` — function · line 213

```
def _agentic_additive_schema_updates_unsafe()
```

Takes no arguments and performs the additive schema updates that the guarded wrapper treats as unsafe to run in ordinary startup conditions.

### `lifespan` — function · line 260

```
async def lifespan(app: FastAPI)
```

Provides FastAPI's asynchronous startup and shutdown context, including application initialization performed during startup.

### `health_check` — API endpoint · line 303

```
def health_check()
```

Handles the application's health endpoint and returns a health response.

### `_agentic_health` — API endpoint · line 312

```
async def _agentic_health()
```

Provides the agentic health-check implementation used by the application.

### `_spa_media_type` — function · line 341

```
def _spa_media_type(path)
```

Takes a static-file path and returns the media type to use when serving it.

### `_spa_file_response` — function · line 345

```
def _spa_file_response(path)
```

Takes a static-file path and constructs a response for serving that file.

### `_spa_find_static_dir` — function · line 350

```
def _spa_find_static_dir() -> _SpaPath
```

Searches for the frontend static directory and returns its path when found.

### `_agentic_spa_root` — API endpoint · line 372

```
async def _agentic_spa_root()
```

Handles the frontend root route by serving the SPA entry point when static files are available.

### `_agentic_spa_fallback` — API endpoint · line 380

```
async def _agentic_spa_fallback(full_path: str)
```

Handles fallback frontend paths by locating and serving the corresponding SPA content or fallback entry point.

### `_agentic_bootstrap_tables` — function · line 412

```
def _agentic_bootstrap_tables() -> None
```

Takes no arguments and prepares database tables for application startup.

### `_agentic_fill_label` — function · line 476

```
def _agentic_fill_label(_text)
```

Takes a column name and returns a label value suitable for filling a database column.

### `_agentic_fill_entity` — function · line 480

```
def _agentic_fill_entity(_table_name)
```

Takes a table or column description and returns an entity value for filling a database column.

### `_agentic_fill_hint` — function · line 492

```
def _agentic_fill_hint(_table_name, _column_name)
```

Takes a column name and returns a hint value used when constructing fill data.

### `_agentic_fill_check_sql` — function · line 503

```
def _agentic_fill_check_sql(_table, _column)
```

Takes a SQL check expression and returns a value intended to satisfy that check.

### `_agentic_fill_check_values` — function · line 520

```
def _agentic_fill_check_values(_table, _column)
```

Takes a check constraint's allowed values and returns a value from that set.

### `_agentic_fill_check_bounds` — function · line 534

```
def _agentic_fill_check_bounds(_table, _column)
```

Takes check-constraint bounds and returns a value intended to fall within them.

### `_agentic_fill_number` — function · line 559

```
def _agentic_fill_number(_type, _name, _index, _hint)
```

Takes a numeric column description and returns a numeric fill value.

### `_agentic_fill_text` — function · line 585

```
def _agentic_fill_text(_table, _column, _index, _hint)
```

Takes a text column description and returns a text fill value.

### `_agentic_fill_value` — function · line 631

```
def _agentic_fill_value(_table, _column, _index, _lookup)
```

Takes a column and related context and returns a value suitable for filling that column.

### `_agentic_fill_auto_pk` — function · line 705

```
def _agentic_fill_auto_pk(_table)
```

Takes a primary-key column and returns a generated value for it when one is needed.

### `_agentic_fill_rejected_columns` — function · line 714

```
def _agentic_fill_rejected_columns(_table, _message)
```

Takes rejected column information and returns columns to exclude from subsequent fill attempts.

### `_agentic_fill_next_id` — function · line 734

```
def _agentic_fill_next_id(_column)
```

Takes an identifier column and returns the next identifier value for a fill operation.

### `_agentic_fill_vary` — function · line 741

```
def _agentic_fill_vary(_table, _column, _value, _index, _attempt, _lookup)
```

Takes a fill value and variation context and returns a varied value for another row.

### `_agentic_fill_repair` — function · line 772

```
def _agentic_fill_repair(_table, _auto, _row, _index, _attempt, _exc, _lookup)
```

Takes fill data and rejection information and returns repaired data for a retry.

### `_agentic_fill_insert` — function · line 799

```
def _agentic_fill_insert(_table, _auto, _rows, _lookup)
```

Takes table data to fill and inserts it into the database.

### `_agentic_fill_empty_tables` — function · line 827

```
def _agentic_fill_empty_tables()
```

Takes no arguments and fills eligible empty tables with generated data.

# Dependencies

Project files this file uses:

- [backend/app/api/__init__.py](/files/backend/app/api/__init__.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `logging`, `contextlib`, `fastapi`, `fastapi.middleware.cors`, `mimetypes`, `pathlib`, `fastapi.responses`

# Related

- [Architecture overview](/architecture.md)
