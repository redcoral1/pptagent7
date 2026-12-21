---
type: Source File
title: frontend/src/components/FactReview.jsx
description: Loads and displays extracted facts for a presentation, with filtering by review status.
resource: frontend/src/components/FactReview.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 150
symbols: 3
source_sha256: 022ea710a8b8a21cece7aff81d2130b4a4f71482fa01a131058708a57451e9fb
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Loads and displays extracted facts for a presentation, with filtering by review status.

# Functions and classes

### `displayValue` — function · line 4

```
function displayValue(value)
```

displayValue(value) converts scalar, array, and object fact values into readable text, using an em dash for empty or unsupported values.

### `classificationLabel` — function · line 22

```
function classificationLabel(value)
```

classificationLabel(value) maps known fact classifications to display labels and otherwise returns the supplied value or an unavailable label.

### `FactReview` — React component · line 32

```
export default function FactReview({ jobId })
```

FactReview({ jobId }) fetches and renders extracted facts for a presentation, including their values, classifications, confidence, conflict groups, warnings, and review-status filter.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
