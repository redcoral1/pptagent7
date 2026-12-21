---
type: Source File
title: frontend/src/components/ProtectedRoute.jsx
description: Restricts access to nested routes or children unless an access token is available.
resource: frontend/src/components/ProtectedRoute.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 17
symbols: 1
source_sha256: ab2ce5e14ca2e53c99f81cb57dfcc90c7eec8a1f603e3ad61e6ee81be373a32b
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Restricts access to nested routes or children unless an access token is available.

# Functions and classes

### `ProtectedRoute` — React component · line 4

```
export default function ProtectedRoute({ children, isLoading = false })
```

ProtectedRoute({ children, isLoading }) renders a session-checking message while loading, redirects unauthenticated users to /login with their current location, or renders the children or nested route outlet.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
