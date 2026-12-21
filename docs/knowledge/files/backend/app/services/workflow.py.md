---
type: Source File
title: backend/app/services/workflow.py
description: Implements database-backed workflow operations for presentation jobs, including status changes, review versions, and export readiness.
resource: backend/app/services/workflow.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 321
symbols: 17
source_sha256: 45ed980e5c161ed25e5104dea0aeaa867439b11342c18778419126ccef087904
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Implements database-backed workflow operations for presentation jobs, including status changes, review versions, and export readiness.

# Functions and classes

### `transition_status` — function · line 72

```
def transition_status(job: PresentationJob, new_status: str, db: Session) -> bool
```

Takes a presentation job, target status, and database session, applies and commits a valid workflow transition (or a transition to failed), and returns whether it succeeded.

### `update_progress` — function · line 101

```
def update_progress(job: PresentationJob, percent: int, db: Session) -> None
```

Takes a job, percentage, and database session, clamps the progress to 0–100, updates the timestamp, and commits the change.

### `set_checkpoint` — function · line 108

```
def set_checkpoint(job: PresentationJob, checkpoint: str, db: Session) -> None
```

Takes a job, checkpoint string, and database session, saves the checkpoint and updated timestamp, and commits the change.

### `add_clarification_item` — function · line 115

```
def add_clarification_item(job: PresentationJob, item: str, db: Session) -> None
```

Takes a job, clarification string, and database session, adds the string only if it is not already present, and commits the update when added.

### `clear_clarification_items` — function · line 125

```
def clear_clarification_items(job: PresentationJob, db: Session) -> None
```

Takes a job and database session, clears its clarification items, updates the timestamp, and commits the change.

### `get_latest_storyline` — function · line 132

```
def get_latest_storyline(job: PresentationJob, db: Session) -> Optional[Storyline]
```

Takes a job and database session and returns its storyline with the highest version number, or None if it has none.

### `get_approved_storyline` — function · line 142

```
def get_approved_storyline(job: PresentationJob, db: Session) -> Optional[Storyline]
```

Takes a job and database session and returns its highest-version storyline whose status is approved, or None if there is none.

### `create_storyline_version` — function · line 155

```
def create_storyline_version(job: PresentationJob, thesis: str, sections: List[Any], evidence_gaps: List[Any], db: Session, status: str='draft') -> Storyline
```

Takes a job, thesis, sections, evidence gaps, database session, and optional status, creates and commits the next numbered storyline version, supersedes the previous latest storyline, and returns the new version.

### `approve_storyline` — function · line 187

```
def approve_storyline(storyline: Storyline, db: Session) -> None
```

Takes a job and database session to approve its storyline and persist the approval.

### `get_latest_artifact` — function · line 194

```
def get_latest_artifact(job: PresentationJob, db: Session) -> Optional[PresentationArtifact]
```

Takes a job and database session and returns its latest presentation artifact version, or None if it has none.

### `get_approved_artifact` — function · line 204

```
def get_approved_artifact(job: PresentationJob, db: Session) -> Optional[PresentationArtifact]
```

Takes a job and database session and returns its approved presentation artifact, or None if there is none.

### `create_artifact_version` — function · line 217

```
def create_artifact_version(job: PresentationJob, pptx_key: Optional[str], pdf_key: Optional[str], manifest: Dict[str, Any], change_summary: Optional[str], db: Session) -> PresentationArtifact
```

Takes a job and artifact-version data with a database session, creates and persists a new numbered artifact version, and returns it.

### `approve_artifact` — function · line 243

```
def approve_artifact(artifact: PresentationArtifact, user_id: UUID, accept_warnings: bool, db: Session) -> bool
```

Takes a job and database session to approve its presentation artifact and persist the approval.

### `get_job_facts` — function · line 275

```
def get_job_facts(job: PresentationJob, db: Session, review_status: Optional[str]=None) -> List[Fact]
```

Takes a job and database session and returns the facts associated with that presentation job.

### `get_job_sources` — function · line 289

```
def get_job_sources(job: PresentationJob, db: Session) -> List[SourceAsset]
```

Takes a job and database session and returns the source assets associated with that presentation job.

### `get_template_profile` — function · line 299

```
def get_template_profile(job: PresentationJob, db: Session) -> Optional[ThemeProfile]
```

Takes a job and database session and returns its associated template profile, if one exists.

### `can_export` — function · line 308

```
def can_export(job: PresentationJob, db: Session) -> tuple[bool, str]
```

Takes a job and database session and returns whether the job is eligible for export.

# Dependencies

Project files this file uses:

- [backend/app/models/presentation.py](/files/backend/app/models/presentation.py.md)

Libraries: `datetime`, `logging`, `typing`, `uuid`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
