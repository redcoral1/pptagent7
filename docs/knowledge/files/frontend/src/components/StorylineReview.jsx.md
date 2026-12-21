---
type: Source File
title: frontend/src/components/StorylineReview.jsx
description: Loads and displays a presentation’s storyline, lets users edit its thesis and evidence gaps, and presents the slide plan for review.
resource: frontend/src/components/StorylineReview.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 316
symbols: 5
source_sha256: fd4e7359e4dc80d686d5c474f3e03ed30d92a6cab0c6dcf646c65e73d1a42205
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Loads and displays a presentation’s storyline, lets users edit its thesis and evidence gaps, and presents the slide plan for review.

# Functions and classes

### `readableEntry` — function · line 4

```
function readableEntry(value)
```

readableEntry(value) converts a string or number to text, extracts a title-like field from an object, or returns a fallback description for unavailable details.

### `linesFrom` — function · line 14

```
function linesFrom(values)
```

linesFrom(values) converts an array of evidence-gap values to newline-separated text, using readableEntry for non-string items, or returns an empty string for non-arrays.

### `StorylineReview` — React component · line 23

```
export default function StorylineReview({ jobId })
```

StorylineReview({ jobId }) fetches and displays the presentation’s storyline, slide plan, and review status, and renders controls for editing and saving the thesis and evidence gaps.

### `handleChange` — function · line 59

```
const handleChange = (e) =>
```

handleChange(event) updates the form field named by the event target with its value or checkbox state, and clears existing save errors and notices.

### `handleSubmit` — function · line 69

```
const handleSubmit = async (event) =>
```

handleSubmit(event) prevents the default form submission, validates the thesis, and sends the edited thesis, existing sections, and newline-separated evidence gaps to updateStoryline for the current job.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
