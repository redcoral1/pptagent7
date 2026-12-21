---
type: Source File
title: frontend/src/components/SourceUpload.jsx
description: Uploads a source file or presentation template for a presentation job and displays the service’s upload status details.
resource: frontend/src/components/SourceUpload.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 79
symbols: 3
source_sha256: 604ebfa192985e7e5af4115ad4ab5f7aed13806ccd2b388fb6f233ee731b3ead
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Uploads a source file or presentation template for a presentation job and displays the service’s upload status details.

# Functions and classes

### `SourceUpload` — React component · line 4

```
export default function SourceUpload({ jobId, onUploaded })
```

SourceUpload({ jobId, onUploaded }) renders file and purpose controls, uploads the selected file for the job, and displays the returned validation, scan, extraction, and size details.

### `handleChange` — function · line 10

```
const handleChange = (e) =>
```

handleChange(event) updates the selected file or purpose in the upload form using the event target’s file, value, or checkbox state.

### `handleSubmit` — function · line 18

```
const handleSubmit = async (e) =>
```

handleSubmit(event) checks that a file and job ID are present, uploads the file with its purpose, calls onUploaded with the upload result when provided, and displays errors or the result.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
