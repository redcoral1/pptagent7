---
type: Source File
title: frontend/src/components/BriefForm.jsx
description: Collects presentation brief details and submits them to create a presentation job.
resource: frontend/src/components/BriefForm.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 134
symbols: 3
source_sha256: 540b2d2ef2c8cc55fed55d5cdd261f7d6e6cab905e14f805e7e0d172b49739ea
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Collects presentation brief details and submits them to create a presentation job.

# Functions and classes

### `BriefForm` — React component · line 18

```
export default function BriefForm({ onCreated })
```

BriefForm({ onCreated }) renders fields for the presentation topic, objective, audience, intended use, output settings, and JSON constraints, and reports a created job through onCreated.

### `handleChange` — function · line 24

```
const handleChange = (e) =>
```

handleChange(event) updates the form field named by the event target with its value or checkbox state.

### `handleSubmit` — function · line 32

```
const handleSubmit = async (e) =>
```

handleSubmit(event) validates the required brief fields and constraints JSON, creates a job with the brief data, calls onCreated with the job when provided, and displays success or error feedback.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
