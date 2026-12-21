---
type: Source File
title: frontend/src/pages/JobDetail.jsx
description: Loads and displays a presentation workspace with its job details, template profile, and review and source-upload sections.
resource: frontend/src/pages/JobDetail.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 295
symbols: 4
source_sha256: 7e7da3350727136ebffcb3eb10a97488adfdb50d5fadad325ac078b427e3dd62
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Loads and displays a presentation workspace with its job details, template profile, and review and source-upload sections.

# Functions and classes

### `displayDate` — function · line 9

```
function displayDate(value)
```

Formats a date value as a locale-formatted date and time, returning an em dash for missing or invalid values.

### `warningText` — function · line 17

```
function warningText(warning)
```

Converts a warning string or warning object into display text, using a fallback when its details are unavailable.

### `TemplateProfile` — React component · line 27

```
function TemplateProfile({ jobId })
```

Loads and displays a presentation’s template analysis status, confirmation date, preview metadata availability, and warnings for the given job ID, with refresh and retry controls.

### `JobDetail` — React component · line 134

```
export default function JobDetail()
```

Loads the presentation identified by the route’s job ID and displays its workspace, or loading and error states with retry and navigation controls.

# Dependencies

Project files this file uses:

- [frontend/src/components/ArtifactReview.jsx](/files/frontend/src/components/ArtifactReview.jsx.md)
- [frontend/src/components/FactReview.jsx](/files/frontend/src/components/FactReview.jsx.md)
- [frontend/src/components/SourceUpload.jsx](/files/frontend/src/components/SourceUpload.jsx.md)
- [frontend/src/components/StorylineReview.jsx](/files/frontend/src/components/StorylineReview.jsx.md)
- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
