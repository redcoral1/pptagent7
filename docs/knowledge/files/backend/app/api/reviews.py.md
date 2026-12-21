---
type: Source File
title: backend/app/api/reviews.py
description: Defines a legacy source-upload route that checks job ownership but reports that upload storage is unavailable, plus a health-check response route.
resource: backend/app/api/reviews.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 105
symbols: 2
source_sha256: 0520a4acb72b8438c2b4421ee36754993d7449bff90332a83dfe6677fc33b7e8
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Defines a legacy source-upload route that checks job ownership but reports that upload storage is unavailable, plus a health-check response route.

# Functions and classes

### `upload_source` — API endpoint · line 65

```
async def upload_source(job_id: UUID, file: bytes=None, purpose: str=Query('source', pattern='^(source|template)$'), current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> SourceResponse
```

Handles `POST /api/jobs/{job_id}/sources`, taking a job UUID, upload data, purpose, authenticated user, and database session; it returns 404 if the user does not own the job and otherwise reports that upload capability is not configured.

### `health_check_redirect` — API endpoint · line 101

```
async def health_check_redirect()
```

Handles the hidden `GET /api/jobs/health` route and returns JSON with status `ok`.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/presentation.py](/files/backend/app/models/presentation.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/schemas/presentation.py](/files/backend/app/schemas/presentation.py.md)
- [backend/app/security.py](/files/backend/app/security.py.md)

Libraries: `logging`, `typing`, `uuid`, `fastapi`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
