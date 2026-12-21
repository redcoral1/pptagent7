---
type: Architecture
title: PPTAgent7 architecture
description: Stack, components, API, data model, screens and file map of PPTAgent7.
tags:
- architecture
- overview
stack:
- FastAPI
- SQLAlchemy
- Pydantic
- pandas
- React
- Vite
- axios
- React Router
- Recharts
- Docker
- PostgreSQL
files_documented: 57
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Overview

PPTAgent7 has 57 documented source files built with FastAPI, SQLAlchemy, Pydantic, pandas, React, Vite, axios, React Router, Recharts, Docker, PostgreSQL.

Start here, then open a file's doc for every function in it. Each doc links back to its source path; read the source only when the doc is not enough.

# Components

| Part | Files | Entry points |
|------|-------|--------------|
| `(repository root)` | 1 | - |
| `backend` | 28 | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| `frontend` | 28 | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md), [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md) |

# API endpoints

| Method | Path | File |
|--------|------|------|
| GET | `/` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| POST | `/api/auth/login` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/logout` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/password-reset/complete` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/password-reset/request` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/refresh` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/signup` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| GET | `/api/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/api/jobs` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| GET | `/api/jobs/health` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| GET | `/api/jobs/health` | [`backend/app/api/reviews.py`](/files/backend/app/api/reviews.py.md) |
| GET | `/api/jobs/{job_id}` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs/{job_id}/approve` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| GET | `/api/jobs/{job_id}/artifacts` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs/{job_id}/export` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| GET | `/api/jobs/{job_id}/facts` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs/{job_id}/sources` | [`backend/app/api/reviews.py`](/files/backend/app/api/reviews.py.md) |
| POST | `/api/jobs/{job_id}/sources` | [`backend/app/api/sources.py`](/files/backend/app/api/sources.py.md) |
| GET | `/api/jobs/{job_id}/storyline` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| PUT | `/api/jobs/{job_id}/storyline` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| GET | `/api/jobs/{job_id}/template-profile` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| GET | `/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/{full_path:path}` | [`backend/app/main.py`](/files/backend/app/main.py.md) |

# Data model

| Table | Model | Columns | File |
|-------|-------|---------|------|
| `deckforge_element_specs` | `ElementSpec` | id, slide_spec_id, component_id, element_type, specification, locked, created_at, updated_at | [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) |
| `deckforge_facts` | `Fact` | id, presentation_job_id, label, value, unit, classification, confidence, review_status, conflict_group, warning, created_at | [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) |
| `deckforge_password_reset_tokens` | `PasswordResetToken` | id, user_id, token_hash, expires_at, used_at, created_at | [`backend/app/models/user.py`](/files/backend/app/models/user.py.md) |
| `deckforge_presentation_artifacts` | `PresentationArtifact` | id, presentation_job_id, version_number, pptx_storage_key, pdf_storage_key, manifest, change_summary, approval_status, approved_by, approved_at, created_at | [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) |
| `deckforge_presentation_jobs` | `PresentationJob` | id, owner_id, topic, objective, audience, intended_use, slide_count, duration_minutes, tone, language, aspect_ratio, output_format | [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) |
| `deckforge_qa_results` | `QAResult` | id, presentation_artifact_id, status, findings, summary, created_at | [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) |
| `deckforge_refresh_tokens` | `RefreshToken` | id, user_id, token_hash, expires_at, revoked_at, created_at | [`backend/app/models/user.py`](/files/backend/app/models/user.py.md) |
| `deckforge_slide_specs` | `SlideSpec` | id, storyline_id, position, purpose, headline, key_takeaway, slide_content, locked, created_at, updated_at | [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) |
| `deckforge_source_assets` | `SourceAsset` | id, presentation_job_id, uploaded_by, original_filename, media_type, file_type, size_bytes, storage_key, validation_status, malware_scan_status, extraction_status, extraction_metadata | [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) |
| `deckforge_source_references` | `SourceReference` | id, source_asset_id, fact_id, location_type, location_value, excerpt, created_at | [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) |
| `deckforge_storylines` | `Storyline` | id, presentation_job_id, version_number, thesis, sections, evidence_gaps, status, approved_at, created_at | [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) |
| `deckforge_theme_profiles` | `ThemeProfile` | id, presentation_job_id, source_asset_id, profile_data, preview_data, analysis_status, warnings, confirmed_at, created_at | [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) |
| `deckforge_users` | `User` | id, email, password_hash, role, created_at, updated_at | [`backend/app/models/user.py`](/files/backend/app/models/user.py.md) |

# Screens

| URL | Component | File |
|-----|-----------|------|
| `/jobs` | `JobList` | [`frontend/src/pages/JobList.jsx`](/files/frontend/src/pages/JobList.jsx.md) |
| `/jobs/:jobId` | `JobDetail` | [`frontend/src/pages/JobDetail.jsx`](/files/frontend/src/pages/JobDetail.jsx.md) |
| `/` | `Navigate` | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) |
| `/login` | `Login` | [`frontend/src/pages/Login.jsx`](/files/frontend/src/pages/Login.jsx.md) |
| `/signup` | `Signup` | [`frontend/src/pages/Signup.jsx`](/files/frontend/src/pages/Signup.jsx.md) |
| `/password-reset` | `PasswordReset` | [`frontend/src/pages/PasswordReset.jsx`](/files/frontend/src/pages/PasswordReset.jsx.md) |
| `/jobs/*` | `ProtectedWorkspace` | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) |
| `*` | `Navigate` | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) |

# File map

Every documented file, grouped by folder: path, role and a short description.

## Repository root

| File | Role | Description |
|------|------|-------------|
| [`Dockerfile`](/files/Dockerfile.md) | Container build | Builds the container image from node:20-slim, python:3.11-slim; starts with ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "3000"]. |

## `backend/`

| File | Role | Description |
|------|------|-------------|
| [`backend/requirements.txt`](/files/backend/requirements.txt.md) | Python dependencies | Python packages: fastapi, uvicorn, pydantic, pydantic-settings, sqlalchemy, alembic, psycopg2-binary, python-multipart, python-dotenv, httpx, boto3, passlib,… |
| [`backend/secretsmanager.py`](/files/backend/secretsmanager.py.md) | Python module | Loads application secrets from AWS Secrets Manager with environment-variable fallbacks and provides database and AWS configuration values. |

## `backend/app/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/__init__.py`](/files/backend/app/__init__.py.md) | Python module | Package init. |
| [`backend/app/agentic_db_schema.py`](/files/backend/app/agentic_db_schema.py.md) | Python module | Python module (agentic_db_schema.py). |
| [`backend/app/database.py`](/files/backend/app/database.py.md) | Database connection | Creates the PostgreSQL SQLAlchemy engine and session factory, provides a database-session dependency, and configures database behavior. |
| [`backend/app/main.py`](/files/backend/app/main.py.md) | Application entry point | Configures the FastAPI application, initializes database schema and startup data, and serves health checks and the frontend when available. |
| [`backend/app/secretsmanager.py`](/files/backend/app/secretsmanager.py.md) | Python module | Loads application secrets from AWS Secrets Manager with environment-variable fallbacks and provides database and AWS configuration values. |
| [`backend/app/security.py`](/files/backend/app/security.py.md) | Python module | This module implements JWT access-token creation and verification, password and refresh-token utilities, and FastAPI dependencies for authenticated users and… |

## `backend/app/api/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/api/__init__.py`](/files/backend/app/api/__init__.py.md) | Python module | Package init. |
| [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) | API routes | Defines account registration, login, token renewal, logout, and password-reset API routes. |
| [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) | API routes | Defines authenticated API routes for creating, listing, retrieving, reviewing, and exporting presentation jobs and their related data. |
| [`backend/app/api/reviews.py`](/files/backend/app/api/reviews.py.md) | API routes | Defines a legacy source-upload route that checks job ownership but reports that upload storage is unavailable, plus a health-check response route. |
| [`backend/app/api/sources.py`](/files/backend/app/api/sources.py.md) | API routes | Defines the authenticated API route for validating source-file uploads and recording their metadata against a presentation job. |

## `backend/app/models/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/models/__init__.py`](/files/backend/app/models/__init__.py.md) | Database models | Marks the application’s database models directory as a Python package. |
| [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) | Database models | Defines SQLAlchemy models for presentation jobs, uploaded sources, source provenance, extracted facts, presentation design and storyline data, generated… |
| [`backend/app/models/user.py`](/files/backend/app/models/user.py.md) | Database models | Defines the SQLAlchemy models for user accounts, refresh-token sessions, and password-reset tokens. |

## `backend/app/schemas/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/schemas/__init__.py`](/files/backend/app/schemas/__init__.py.md) | Request/response schemas | Marks the schemas directory as a Python package. |
| [`backend/app/schemas/auth.py`](/files/backend/app/schemas/auth.py.md) | Request/response schemas | Defines Pydantic request and response schemas for account signup, login, user data, authentication, password resets, messages, and errors. |
| [`backend/app/schemas/presentation.py`](/files/backend/app/schemas/presentation.py.md) | Request/response schemas | Defines Pydantic request and response schemas for presentation jobs, sources, facts, templates, storylines, approvals, quality results, artifacts, exports,… |

## `backend/app/services/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/services/__init__.py`](/files/backend/app/services/__init__.py.md) | Business logic (service) | Marks the services directory as a Python package. |
| [`backend/app/services/workflow.py`](/files/backend/app/services/workflow.py.md) | Business logic (service) | Implements database-backed workflow operations for presentation jobs, including status changes, review versions, and export readiness. |

## `backend/tests/`

| File | Role | Description |
|------|------|-------------|
| [`backend/tests/__init__.py`](/files/backend/tests/__init__.py.md) | Tests | Package init. |
| [`backend/tests/conftest.py`](/files/backend/tests/conftest.py.md) | Tests | This file configures backend pytest application and database fixtures, test-database preparation, and optional per-test time limits. |
| [`backend/tests/test_auth.py`](/files/backend/tests/test_auth.py.md) | Tests | This file tests the authentication API’s signup, login, refresh-token, logout, password-reset, and protected-route behavior. |
| [`backend/tests/test_contract_journeys.py`](/files/backend/tests/test_contract_journeys.py.md) | Tests | Tests authentication journeys, job-owner isolation, and the API health endpoint using FastAPI's test client. |
| [`backend/tests/test_jobs.py`](/files/backend/tests/test_jobs.py.md) | Tests | This file tests authenticated job creation, job listing and filtering, and retrieval of an individual job. |
| [`backend/tests/test_sources.py`](/files/backend/tests/test_sources.py.md) | Tests | This file tests authenticated job-source uploads and retrieval of job facts, template profiles, and storylines. |
| [`backend/tests/test_zz_api_smoke.py`](/files/backend/tests/test_zz_api_smoke.py.md) | Tests | Smoke-tests app import and parameterless `/api` GET routes against the test app while blocking external network access. |

## `frontend/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/index.html`](/files/frontend/index.html.md) | HTML page | HTML page titled "PPTAgent7". |
| [`frontend/package.json`](/files/frontend/package.json.md) | Node package manifest | Package `pptagent7-frontend` v1.0.0; dependencies: axios, react, react-dom, react-router-dom, recharts; scripts: dev, build, test |
| [`frontend/vite.config.js`](/files/frontend/vite.config.js.md) | Build/tool configuration | Build/tool configuration (vite.config.js). |

## `frontend/scripts/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/scripts/agentic-syntax-check.cjs`](/files/frontend/scripts/agentic-syntax-check.cjs.md) | Script | Script (agentic-syntax-check.cjs). |

## `frontend/src/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) | App shell and routing | Defines the application shell, authentication-aware navigation, and routes for account access and the presentation workspace. |
| [`frontend/src/App.smoke.test.jsx`](/files/frontend/src/App.smoke.test.jsx.md) | Tests | Render smoke test (generated by the pipeline — deterministic). |
| [`frontend/src/App.test.jsx`](/files/frontend/src/App.test.jsx.md) | Tests | Tests (App.test.jsx). |
| [`frontend/src/agentic-base.css`](/files/frontend/src/agentic-base.css.md) | Stylesheet | Styles. |
| [`frontend/src/contract-journey.test.jsx`](/files/frontend/src/contract-journey.test.jsx.md) | Tests | Tests (contract-journey.test.jsx). |
| [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md) | Frontend entry point | Frontend entry point (main.jsx). |

## `frontend/src/components/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/components/ArtifactReview.jsx`](/files/frontend/src/components/ArtifactReview.jsx.md) | UI component | Renders a presentation job's artifact-version review screen with quality findings, approval controls, and export actions. |
| [`frontend/src/components/BriefForm.jsx`](/files/frontend/src/components/BriefForm.jsx.md) | UI component | Collects presentation brief details and submits them to create a presentation job. |
| [`frontend/src/components/FactReview.jsx`](/files/frontend/src/components/FactReview.jsx.md) | UI component | Loads and displays extracted facts for a presentation, with filtering by review status. |
| [`frontend/src/components/ProtectedRoute.jsx`](/files/frontend/src/components/ProtectedRoute.jsx.md) | UI component | Restricts access to nested routes or children unless an access token is available. |
| [`frontend/src/components/SourceUpload.jsx`](/files/frontend/src/components/SourceUpload.jsx.md) | UI component | Uploads a source file or presentation template for a presentation job and displays the service’s upload status details. |
| [`frontend/src/components/StorylineReview.jsx`](/files/frontend/src/components/StorylineReview.jsx.md) | UI component | Loads and displays a presentation’s storyline, lets users edit its thesis and evidence gaps, and presents the slide plan for review. |
| [`frontend/src/components/StorylineReview.syntax.test.jsx`](/files/frontend/src/components/StorylineReview.syntax.test.jsx.md) | UI component | Tests that StorylineReview renders a fetched slide outline and submits edited thesis and evidence-gap data. |

## `frontend/src/context/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/context/AuthContext.jsx`](/files/frontend/src/context/AuthContext.jsx.md) | State management | This file provides React components with the application’s authentication session state and sign-out action. |

## `frontend/src/pages/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/pages/JobDetail.jsx`](/files/frontend/src/pages/JobDetail.jsx.md) | Page (screen) | Loads and displays a presentation workspace with its job details, template profile, and review and source-upload sections. |
| [`frontend/src/pages/JobList.jsx`](/files/frontend/src/pages/JobList.jsx.md) | Page (screen) | Displays the user’s presentations with status filtering and pagination, and lets the user create a brief or open a presentation. |
| [`frontend/src/pages/Login.jsx`](/files/frontend/src/pages/Login.jsx.md) | Page (screen) | Provides the sign-in screen, validates credentials, submits them to the login API, and returns the user to their previous route or the presentations page. |
| [`frontend/src/pages/PasswordReset.jsx`](/files/frontend/src/pages/PasswordReset.jsx.md) | Page (screen) | Provides a screen to request password-reset instructions or submit a reset token and new password. |
| [`frontend/src/pages/Signup.jsx`](/files/frontend/src/pages/Signup.jsx.md) | Page (screen) | Provides account registration with email and password validation and displays account-creation results. |

## `frontend/src/services/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/services/api.js`](/files/frontend/src/services/api.js.md) | API client | Provides frontend functions for authentication, session renewal, and requests to the backend health, job, review, artifact, export, and source-upload APIs. |
| [`frontend/src/services/api.test.js`](/files/frontend/src/services/api.test.js.md) | API client | Tests that session refresh is skipped when no refresh token is stored and that the API compatibility object exposes operations for job creation, source… |
| [`frontend/src/services/http.js`](/files/frontend/src/services/http.js.md) | API client | Provides a shared fetch-based HTTP client that builds API URLs, serializes request bodies, parses responses, and reports readable errors. |

## `frontend/src/styles/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/styles/app.css`](/files/frontend/src/styles/app.css.md) | Stylesheet | Styles for #root, .brand-mark, .app-header, .brand, .app-navigation, .nav-link, .nav-signout, .app-main. |

## `frontend/src/test/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/test/setup.js`](/files/frontend/src/test/setup.js.md) | Script | Script (setup.js). |
