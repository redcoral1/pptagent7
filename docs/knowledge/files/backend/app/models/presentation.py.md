---
type: Source File
title: backend/app/models/presentation.py
description: Defines SQLAlchemy models for presentation jobs, uploaded sources, source provenance, extracted facts, presentation design and storyline data, generated artifacts, and quality checks.
resource: backend/app/models/presentation.py
tags:
- python
- database-models
role: Database models
language: python
lines: 232
symbols: 10
source_sha256: ffabda8b6a2b3f8a428b373e4e6316fb10337bea03c9f1b07a2c454b149589f3
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Defines SQLAlchemy models for presentation jobs, uploaded sources, source provenance, extracted facts, presentation design and storyline data, generated artifacts, and quality checks.

# Functions and classes

### `PresentationJob` — class · line 29

```
class PresentationJob(Base)
```

Maps the `deckforge_presentation_jobs` table and stores a user's presentation brief, workflow status, progress, execution metadata, and related presentation records.

### `SourceAsset` — class · line 63

```
class SourceAsset(Base)
```

Maps the `deckforge_source_assets` table and stores uploaded-file metadata and processing statuses for a presentation job.

### `SourceReference` — class · line 86

```
class SourceReference(Base)
```

Maps the `deckforge_source_references` table and records a source asset's location or excerpt supporting a fact.

### `Fact` — class · line 103

```
class Fact(Base)
```

Maps the `deckforge_facts` table and stores an extracted fact associated with a presentation job.

### `ThemeProfile` — class · line 124

```
class ThemeProfile(Base)
```

Maps the theme-profile table and stores presentation-job theme or template-profile data.

### `Storyline` — class · line 142

```
class Storyline(Base)
```

Maps the storyline table and stores a presentation job's narrative structure.

### `SlideSpec` — class · line 161

```
class SlideSpec(Base)
```

Maps the slide-specification table and stores an individual slide's specification.

### `ElementSpec` — class · line 181

```
class ElementSpec(Base)
```

Maps the element-specification table and stores a presentation element's specification.

### `PresentationArtifact` — class · line 198

```
class PresentationArtifact(Base)
```

Maps the presentation-artifact table and stores metadata for an artifact generated for a presentation job.

### `QAResult` — class · line 219

```
class QAResult(Base)
```

Maps the quality-assurance result table and stores a result of checking presentation output.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `uuid`, `datetime`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
