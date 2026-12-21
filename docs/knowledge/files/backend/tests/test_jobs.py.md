---
type: Source File
title: backend/tests/test_jobs.py
description: This file tests authenticated job creation, job listing and filtering, and retrieval of an individual job.
resource: backend/tests/test_jobs.py
tags:
- python
- tests
role: Tests
language: python
lines: 199
symbols: 14
source_sha256: edf025a0093f09e63337df5b3cd62770064e8ef5008907a71b3d3f2856f259eb
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

This file tests authenticated job creation, job listing and filtering, and retrieval of an individual job.

# Functions and classes

### `client` — function · line 26

```
def client()
```

The module-scoped client fixture takes no arguments and returns a FastAPI TestClient for the application.

### `auth_headers` — function · line 31

```
def auth_headers(client: TestClient, db: Session)
```

This fixture takes the API client and database session, signs up and logs in a test user, and returns an Authorization header containing the access token.

### `TestJobCreate` — class · line 47

```
class TestJobCreate
```

TestJobCreate groups tests for job creation, optional job fields, authentication, and required-field validation.

#### `TestJobCreate.test_create_job_success` — method · line 48

```
def test_create_job_success(self, client: TestClient, auth_headers: dict)
```

This test takes the API client and authentication headers, posts a job brief to /api/jobs, and checks for status 201, a job ID, the submitted topic, brief_submitted status, and zero progress.

#### `TestJobCreate.test_create_job_with_optional_fields` — method · line 67

```
def test_create_job_with_optional_fields(self, client: TestClient, auth_headers: dict)
```

This test takes the API client and authentication headers, creates a job with optional presentation settings, and checks that the response includes the requested slide count, duration, and tone.

#### `TestJobCreate.test_create_job_requires_auth` — method · line 91

```
def test_create_job_requires_auth(self, client: TestClient)
```

This test takes the API client, posts a job brief without authentication, and checks that the response returns 401.

#### `TestJobCreate.test_create_job_validates_required_fields` — method · line 104

```
def test_create_job_validates_required_fields(self, client: TestClient, auth_headers: dict)
```

This test takes the API client and authentication headers, posts a job with required brief fields missing, and checks that the response returns 422.

### `TestJobList` — class · line 116

```
class TestJobList
```

TestJobList groups tests for listing the authenticated user’s jobs, pagination, and status filtering.

#### `TestJobList.test_list_jobs_returns_user_jobs_only` — method · line 117

```
def test_list_jobs_returns_user_jobs_only(self, client: TestClient, auth_headers: dict, db: Session)
```

This test takes the API client, authentication headers, and database session, creates a job and requests GET /api/jobs, and checks for an items list and total count containing at least one job.

#### `TestJobList.test_list_jobs_pagination` — method · line 139

```
def test_list_jobs_pagination(self, client: TestClient, auth_headers: dict)
```

This test takes the API client and authentication headers, creates several jobs and requests GET /api/jobs with limit and offset parameters, and checks that no more than the requested number of items is returned.

#### `TestJobList.test_list_jobs_filter_by_status` — method · line 162

```
def test_list_jobs_filter_by_status(self, client: TestClient, auth_headers: dict)
```

This test takes the API client and authentication headers, requests GET /api/jobs with status=brief_submitted, and checks that the response returns 200.

### `TestJobGet` — class · line 172

```
class TestJobGet
```

TestJobGet groups tests for retrieving jobs by ID and handling missing jobs.

#### `TestJobGet.test_get_job_by_id` — method · line 173

```
def test_get_job_by_id(self, client: TestClient, auth_headers: dict)
```

This test takes the API client and authentication headers, creates a job and requests it by ID, and checks the individual-job response.

#### `TestJobGet.test_get_nonexistent_job_returns_404` — method · line 193

```
def test_get_nonexistent_job_returns_404(self, client: TestClient, auth_headers: dict)
```

This test takes the API client and authentication headers, requests a nonexistent job ID, and checks that the response returns 404.

# Dependencies

Project files this file uses:

- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)

Libraries: `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
