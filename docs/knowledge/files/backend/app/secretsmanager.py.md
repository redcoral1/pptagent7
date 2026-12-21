---
type: Source File
title: backend/app/secretsmanager.py
description: Loads application secrets from AWS Secrets Manager with environment-variable fallbacks and provides database and AWS configuration values.
resource: backend/app/secretsmanager.py
tags:
- python
- python-module
role: Python module
language: python
lines: 100
symbols: 5
source_sha256: ee07dfd45c2533d26e58d2c5b82aae89e050146dd0378188ae8aec2f87fb08cb
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Loads application secrets from AWS Secrets Manager with environment-variable fallbacks and provides database and AWS configuration values.

# Functions and classes

### `_sanitize_db_url` — function · line 8

```
def _sanitize_db_url(url: str) -> str
```

Takes a database URL and returns it with an unencoded password portion URL-encoded when a supported URL contains multiple `@` characters, or returns the input unchanged otherwise.

### `get_secret` — function · line 21

```
def get_secret(key: str=None, default: str=None)
```

Takes an optional secret key and default, fetches the `app_secrets` secret from AWS Secrets Manager with environment variables as fallback, and returns either the requested value or the secrets dictionary with database URLs sanitized.

### `get_bedrock_model_id` — function · line 75

```
def get_bedrock_model_id() -> str
```

Takes no inputs and returns the `BEDROCK_MODEL_ID` secret, defaulting to `zai.glm-5`.

### `get_aws_region` — function · line 79

```
def get_aws_region() -> str
```

Takes no inputs and returns the `AWS_REGION` secret, defaulting to `ap-south-1`.

### `get_database_url` — function · line 83

```
def get_database_url() -> str
```

Takes no inputs and returns a PostgreSQL URL assembled from the `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, and `DB_PASSWORD` secrets, or a sanitized `DATABASE_URL` fallback.

# Dependencies

Libraries: `os`, `json`, `logging`, `urllib.parse`

# Related

- [Architecture overview](/architecture.md)
