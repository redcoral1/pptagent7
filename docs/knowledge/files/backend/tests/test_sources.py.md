---
type: Source File
title: backend/tests/test_sources.py
description: This file tests authenticated job-source uploads and retrieval of job facts, template profiles, and storylines.
resource: backend/tests/test_sources.py
tags:
- python
- tests
role: Tests
language: python
lines: 177
symbols: 18
source_sha256: a4b1647c202a328fe1ec4dec3e03bd21bd71cff804b84e96be74b1e81499f525
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

This file tests authenticated job-source uploads and retrieval of job facts, template profiles, and storylines.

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

### `job_id` — function · line 48

```
def job_id(client: TestClient, auth_headers: dict)
```

This fixture takes the API client and authentication headers, creates a job through POST /api/jobs, and returns the job ID from the response.

### `TestSourceUpload` — class · line 63

```
class TestSourceUpload
```

TestSourceUpload groups tests for uploading source files to jobs and validating upload authorization, job existence, and file type.

#### `TestSourceUpload.test_upload_source_file` — method · line 64

```
def test_upload_source_file(self, client: TestClient, auth_headers: dict, job_id: str)
```

This test takes the API client, authentication headers, and job ID, uploads a text file to /api/jobs/{job_id}/sources, and checks for status 201 and source metadata including the filename and validation status.

#### `TestSourceUpload.test_upload_requires_auth` — method · line 80

```
def test_upload_requires_auth(self, client: TestClient, job_id: str)
```

This test takes the API client and job ID, uploads a text file without authentication to /api/jobs/{job_id}/sources, and checks that the response returns 401.

#### `TestSourceUpload.test_upload_to_nonexistent_job_returns_404` — method · line 91

```
def test_upload_to_nonexistent_job_returns_404(self, client: TestClient, auth_headers: dict)
```

This test takes the API client and authentication headers, uploads a text file using a random job ID, and checks that the response returns 404.

#### `TestSourceUpload.test_upload_validates_file_type` — method · line 107

```
def test_upload_validates_file_type(self, client: TestClient, auth_headers: dict, job_id: str)
```

This test takes the API client and authentication headers, uploads an unsupported .xyz file, and checks that the response returns 415.

### `TestFactReview` — class · line 120

```
class TestFactReview
```

TestFactReview groups tests for retrieving a job’s extracted facts and checking authorization and job existence.

#### `TestFactReview.test_get_facts_for_job` — method · line 121

```
def test_get_facts_for_job(self, client: TestClient, auth_headers: dict, job_id: str)
```

This test takes the API client, authentication headers, and job ID, requests /api/jobs/{job_id}/facts, and checks for a 200 response containing an items field.

#### `TestFactReview.test_get_facts_requires_auth` — method · line 131

```
def test_get_facts_requires_auth(self, client: TestClient, job_id: str)
```

This test takes the API client and job ID, requests the job facts without authentication, and checks that the response returns 401.

#### `TestFactReview.test_get_facts_nonexistent_job_returns_404` — method · line 136

```
def test_get_facts_nonexistent_job_returns_404(self, client: TestClient, auth_headers: dict)
```

This test takes the API client and authentication headers, requests facts for a random job ID, and checks that the response returns 404.

### `TestTemplateProfile` — class · line 149

```
class TestTemplateProfile
```

TestTemplateProfile groups tests for retrieving a job’s template profile and checking authentication.

#### `TestTemplateProfile.test_get_template_profile` — method · line 150

```
def test_get_template_profile(self, client: TestClient, auth_headers: dict, job_id: str)
```

This test takes the API client, authentication headers, and job ID, requests /api/jobs/{job_id}/template-profile, and accepts either a 200 or 404 response.

#### `TestTemplateProfile.test_get_template_profile_requires_auth` — method · line 158

```
def test_get_template_profile_requires_auth(self, client: TestClient, job_id: str)
```

This test takes the API client and job ID, requests the template profile without authentication, and checks that the response returns 401.

### `TestStoryline` — class · line 164

```
class TestStoryline
```

TestStoryline groups tests for retrieving a job’s storyline and checking authentication.

#### `TestStoryline.test_get_storyline` — method · line 165

```
def test_get_storyline(self, client: TestClient, auth_headers: dict, job_id: str)
```

This test takes the API client, authentication headers, and job ID, requests /api/jobs/{job_id}/storyline, and accepts either a 200 or 404 response.

#### `TestStoryline.test_get_storyline_requires_auth` — method · line 173

```
def test_get_storyline_requires_auth(self, client: TestClient, job_id: str)
```

This test takes the API client and job ID, requests the storyline without authentication, and checks that the response returns 401.

# Dependencies

Project files this file uses:

- [backend/app/main.py](/files/backend/app/main.py.md)

Libraries: `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`, `io`

# Related

- [Architecture overview](/architecture.md)
