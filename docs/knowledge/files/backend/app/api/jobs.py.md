---
type: Source File
title: backend/app/api/jobs.py
description: Defines authenticated API routes for creating, listing, retrieving, reviewing, and exporting presentation jobs and their related data.
resource: backend/app/api/jobs.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 634
symbols: 11
source_sha256: 6b62ced1e9f17e797b074bd17187bc399aefb03deedf9f520a5f73799e8275da
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Defines authenticated API routes for creating, listing, retrieving, reviewing, and exporting presentation jobs and their related data.

# Functions and classes

### `health_check` — API endpoint · line 53

```
def health_check() -> HealthResponse
```

Handles `GET /api/jobs/health` and returns a health response with status `ok`.

### `create_job` — API endpoint · line 67

```
def create_job(request: JobCreateRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> JobResponse
```

Handles `POST /api/jobs`, taking a validated job brief and authenticated user, saving a `PresentationJob`, and returning its job response.

### `list_jobs` — API endpoint · line 126

```
def list_jobs(status_filter: Optional[str]=Query(None, alias='status', max_length=40), limit: int=Query(20, ge=1, le=100), offset: int=Query(0, ge=0), current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> JobListResponse
```

Handles `GET /api/jobs`, taking optional status and pagination parameters plus the authenticated user, and returning that user's matching jobs and total count.

### `get_job` — API endpoint · line 182

```
def get_job(job_id: UUID, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> JobResponse
```

Handles `GET /api/jobs/{job_id}`, taking a job UUID and authenticated user and returning the job when accessible.

### `get_job_facts` — API endpoint · line 229

```
def get_job_facts(job_id: UUID, review_status: Optional[str]=Query(None, max_length=30), current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> FactListResponse
```

Handles the job-facts endpoint, taking a job UUID and authenticated user and returning the job's fact data.

### `get_template_profile` — API endpoint · line 285

```
def get_template_profile(job_id: UUID, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> TemplateProfileResponse
```

Handles the template-profile endpoint, taking a job UUID and authenticated user and returning its template profile data.

### `get_storyline` — API endpoint · line 336

```
def get_storyline(job_id: UUID, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> StorylineResponse
```

Handles the storyline endpoint, taking a job UUID and authenticated user and returning the job's storyline.

### `update_storyline` — API endpoint · line 407

```
def update_storyline(job_id: UUID, request: StorylineUpdateRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> StorylineResponse
```

Handles a storyline update request for a job, taking its UUID, validated update data, and authenticated user and returning the updated storyline.

### `approve_job` — API endpoint · line 464

```
def approve_job(job_id: UUID, request: ApprovalRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> ApprovalResponse
```

Handles a job approval request, taking a job UUID, approval data, and authenticated user and returning the approval result.

### `list_artifacts` — API endpoint · line 524

```
def list_artifacts(job_id: UUID, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> ArtifactListResponse
```

Handles the artifacts endpoint, taking a job UUID and authenticated user and returning the job's presentation artifacts.

### `export_job` — API endpoint · line 591

```
def export_job(job_id: UUID, request: ExportRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> ExportResponse
```

Handles a job export request, taking a job UUID, export options, and authenticated user and returning export information.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/presentation.py](/files/backend/app/models/presentation.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/schemas/presentation.py](/files/backend/app/schemas/presentation.py.md)
- [backend/app/security.py](/files/backend/app/security.py.md)

Libraries: `logging`, `typing`, `uuid`, `fastapi`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
