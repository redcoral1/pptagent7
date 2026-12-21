---
type: Source File
title: backend/app/schemas/presentation.py
description: Defines Pydantic request and response schemas for presentation jobs, sources, facts, templates, storylines, approvals, quality results, artifacts, exports, and health or capability responses.
resource: backend/app/schemas/presentation.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 348
symbols: 34
source_sha256: 53a7553cf2bd0d0b80115beab979b2a9c130b49774871c78172c280023c334ea
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Defines Pydantic request and response schemas for presentation jobs, sources, facts, templates, storylines, approvals, quality results, artifacts, exports, and health or capability responses.

# Functions and classes

### `_agentic_lenient_value` — function · line 13

```
def _agentic_lenient_value(cls, name, value)
```

Takes a schema class, field name, and value and converts selected database value types to the declared field type where possible, returning the original value when no conversion applies or conversion fails.

### `JobCreateRequest` — class · line 60

```
class JobCreateRequest(BaseModel)
```

Validates presentation-job creation input, including topic, objective, audience, intended use, optional slide and duration limits, language, format, and constraints, and returns a validated request model.

### `JobResponse` — class · line 76

```
class JobResponse(BaseModel)
```

Validates or serializes a presentation job's identifying, brief, status, progress, checkpoint, clarification, and timestamp fields into a response model.

#### `JobResponse._agentic_lenient` — method · line 101

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding job response field.

### `JobListResponse` — class · line 105

```
class JobListResponse(BaseModel)
```

Validates or serializes a paginated collection of job responses with total, limit, and offset fields.

#### `JobListResponse._agentic_lenient` — method · line 115

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding job-list response field.

### `SourceResponse` — class · line 119

```
class SourceResponse(BaseModel)
```

Validates or serializes a source file's job association, filename, media type, size, processing statuses, and creation time into a response model.

#### `SourceResponse._agentic_lenient` — method · line 136

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding source response field.

### `FactResponse` — class · line 140

```
class FactResponse(BaseModel)
```

Validates or serializes an extracted fact's label, value, unit, classification, confidence, review status, conflict group, warning, and creation time.

#### `FactResponse._agentic_lenient` — method · line 157

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding fact response field.

### `FactListResponse` — class · line 161

```
class FactListResponse(BaseModel)
```

Defines the response schema for a collection of extracted fact responses.

#### `FactListResponse._agentic_lenient` — method · line 169

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding fact-list response field.

### `TemplateProfileResponse` — class · line 173

```
class TemplateProfileResponse(BaseModel)
```

Defines the response schema for a presentation job's analyzed template profile.

#### `TemplateProfileResponse._agentic_lenient` — method · line 189

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding template-profile response field.

### `SlideSpecResponse` — class · line 193

```
class SlideSpecResponse(BaseModel)
```

Defines the response schema for a presentation slide specification.

#### `SlideSpecResponse._agentic_lenient` — method · line 207

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding slide-spec response field.

### `StorylineResponse` — class · line 211

```
class StorylineResponse(BaseModel)
```

Defines the response schema for a presentation storyline and its version or content data.

#### `StorylineResponse._agentic_lenient` — method · line 228

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding storyline response field.

### `StorylineUpdateRequest` — class · line 232

```
class StorylineUpdateRequest(BaseModel)
```

Validates input for updating a presentation job's storyline.

### `ApprovalRequest` — class · line 240

```
class ApprovalRequest(BaseModel)
```

Validates input for an approval operation on a presentation job or artifact.

### `ApprovalResponse` — class · line 247

```
class ApprovalResponse(BaseModel)
```

Defines the response schema for the result of a presentation approval operation.

#### `ApprovalResponse._agentic_lenient` — method · line 257

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding approval response field.

### `QAResultResponse` — class · line 261

```
class QAResultResponse(BaseModel)
```

Defines the response schema for a presentation artifact's quality-assurance result.

#### `QAResultResponse._agentic_lenient` — method · line 273

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding QA-result response field.

### `ArtifactResponse` — class · line 277

```
class ArtifactResponse(BaseModel)
```

Defines the response schema for a presentation artifact version and its review or storage data.

#### `ArtifactResponse._agentic_lenient` — method · line 296

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding artifact response field.

### `ArtifactListResponse` — class · line 300

```
class ArtifactListResponse(BaseModel)
```

Defines the response schema for a collection of presentation artifact versions.

#### `ArtifactListResponse._agentic_lenient` — method · line 308

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding artifact-list response field.

### `ExportRequest` — class · line 312

```
class ExportRequest(BaseModel)
```

Validates input specifying the requested presentation export format.

### `ExportResponse` — class · line 318

```
class ExportResponse(BaseModel)
```

Defines the response schema for a presentation export result, including available export information.

#### `ExportResponse._agentic_lenient` — method · line 328

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding export response field.

### `CapabilityUnavailableResponse` — class · line 332

```
class CapabilityUnavailableResponse(BaseModel)
```

Defines the response schema used when a requested application capability is unavailable.

### `HealthResponse` — class · line 339

```
class HealthResponse(BaseModel)
```

Defines the response schema for application health information.

#### `HealthResponse._agentic_lenient` — method · line 346

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic field information and applies lenient value conversion for the corresponding health response field.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`, `uuid`

# Related

- [Architecture overview](/architecture.md)
