---
type: Source File
title: frontend/src/components/ArtifactReview.jsx
description: Renders a presentation job's artifact-version review screen with quality findings, approval controls, and export actions.
resource: frontend/src/components/ArtifactReview.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 258
symbols: 5
source_sha256: f487611c728436cdf928fd787fb1f6c689887b0da54fa7c17bcf50bfc33b6c0d
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Renders a presentation job's artifact-version review screen with quality findings, approval controls, and export actions.

# Functions and classes

### `displayDate` — function · line 4

```
function displayDate(value)
```

Takes a date-like value and returns a localized date and time, or an em dash if the value is missing or invalid.

### `findingText` — function · line 10

```
function findingText(finding)
```

Takes a quality finding and returns its string value, its message, description, or title, or a fallback when details are unavailable.

### `ArtifactReview` — React component · line 16

```
export default function ArtifactReview({ jobId })
```

Takes a jobId, loads and displays that job's artifact versions and quality results, and renders controls to approve or export the latest artifact.

### `handleApprove` — function · line 49

```
const handleApprove = async (event) =>
```

Handles the approval form submission by calling approveJob with the warning-acceptance flag and optional trimmed notes, then displays a notice or error and reloads artifacts.

### `handleExport` — function · line 69

```
const handleExport = async (event) =>
```

Handles the export form submission by calling exportJob with the selected format, then displays the result message and available PPTX or PDF URLs, or an error.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
