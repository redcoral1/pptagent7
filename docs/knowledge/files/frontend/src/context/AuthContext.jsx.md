---
type: Source File
title: frontend/src/context/AuthContext.jsx
description: This file provides React components with the application’s authentication session state and sign-out action.
resource: frontend/src/context/AuthContext.jsx
tags:
- javascript
- state-management
role: State management
language: javascript
lines: 58
symbols: 2
source_sha256: d8279f5e86e0f53671b6ef8c68fcb31ac37a5d9d9e33808da6aa4985443b190e
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

This file provides React components with the application’s authentication session state and sign-out action.

# Functions and classes

### `AuthProvider` — React component · line 6

```
export function AuthProvider({ children })
```

AuthProvider takes React children, initializes and refreshes the session, handles unauthorized responses and sign-out, and renders an AuthContext provider containing loading, authentication, session-version, and sign-out values.

### `useAuth` — React hook · line 53

```
export function useAuth()
```

useAuth takes no arguments and returns the nearest AuthContext value, or throws an error if called outside AuthProvider.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
