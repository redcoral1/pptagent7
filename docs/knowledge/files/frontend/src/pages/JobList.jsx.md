---
type: Source File
title: frontend/src/pages/JobList.jsx
description: Displays the user’s presentations with status filtering and pagination, and lets the user create a brief or open a presentation.
resource: frontend/src/pages/JobList.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 225
symbols: 6
source_sha256: a3a0b975ffe7db8eb4a3765181c5ace1ed27f5745a4c6a30b517004cbbc1e3bc
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Displays the user’s presentations with status filtering and pagination, and lets the user create a brief or open a presentation.

# Functions and classes

### `displayDate` — function · line 8

```
function displayDate(value)
```

Converts a date value to a locale-formatted date string, returning an em dash for missing or invalid values.

### `JobList` — React component · line 14

```
export default function JobList()
```

Loads and displays presentations from the jobs API with status filtering, pagination, refresh and retry controls, and a brief-creation form.

### `handleApplyFilter` — function · line 47

```
const handleApplyFilter = () =>
```

Applies the trimmed draft status as the active filter, resets the offset to zero, and loads the first page of matching presentations.

### `handlePreviousPage` — function · line 54

```
const handlePreviousPage = () =>
```

Moves the presentation list back by one page, without allowing the offset to go below zero, and loads that page.

### `handleNextPage` — function · line 60

```
const handleNextPage = () =>
```

Advances the presentation list by one page and loads presentations at the resulting offset.

### `handleCreated` — function · line 66

```
const handleCreated = async () =>
```

Resets the list to its first page and reloads presentations after a brief has been created.

# Dependencies

Project files this file uses:

- [frontend/src/components/BriefForm.jsx](/files/frontend/src/components/BriefForm.jsx.md)
- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
