---
type: Source File
title: backend/app/api/sources.py
description: Defines the authenticated API route for validating source-file uploads and recording their metadata against a presentation job.
resource: backend/app/api/sources.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 142
symbols: 1
source_sha256: b4fff3d5ab288db2c5159ea908cc722520258d9ea92e68025c49046a29b91518
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Defines the authenticated API route for validating source-file uploads and recording their metadata against a presentation job.

# Functions and classes

### `upload_source` — API endpoint · line 62

```
async def upload_source(job_id: UUID, file: UploadFile=File(...), purpose: str=Form('source'), current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> SourceResponse
```

Handles `POST /api/jobs/{job_id}/sources`, taking a job UUID, multipart file and purpose, authenticated user, and database session; it verifies ownership, checks the 50 MB limit and supported media type, stores a `SourceAsset` metadata record, and returns its source response.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/presentation.py](/files/backend/app/models/presentation.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/schemas/presentation.py](/files/backend/app/schemas/presentation.py.md)
- [backend/app/security.py](/files/backend/app/security.py.md)

Libraries: `logging`, `secrets`, `typing`, `uuid`, `fastapi`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
