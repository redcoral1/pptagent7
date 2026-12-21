---
type: Source File
title: frontend/src/App.jsx
description: Defines the application shell, authentication-aware navigation, and routes for account access and the presentation workspace.
resource: frontend/src/App.jsx
tags:
- javascript
- app-shell-and-routing
role: App shell and routing
language: javascript
lines: 108
symbols: 6
source_sha256: 72e6ce6ca9967cbd22618081f749d0c032e82ac1439789e9d57022a6c17e2995
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Defines the application shell, authentication-aware navigation, and routes for account access and the presentation workspace.

- Screens (routes): `/jobs`, `/jobs/:jobId`, `/`, `/login`, `/signup`, `/password-reset`, `/jobs/*`, `*`

# Functions and classes

### `BrandMark` — React component · line 16

```
function BrandMark()
```

Renders the PPTAgent7 brand mark as an accessible SVG.

### `AppHeader` — React component · line 26

```
function AppHeader()
```

Renders the brand link and navigation for either an authenticated user or a visitor, including sign-out controls for authenticated users.

### `handleSignOut` — function · line 31

```
const handleSignOut = async () =>
```

Sets the sign-out loading state, calls the authentication context’s `signOut`, then clears the loading state and navigates to `/login`; it takes no arguments and returns no rendered content.

### `ProtectedWorkspace` — React component · line 66

```
function ProtectedWorkspace()
```

Checks the authentication loading state and renders protected routes for the job list and job detail screens.

### `AppRoutes` — React component · line 78

```
function AppRoutes()
```

Renders the shared header and footer with routes for login, signup, password reset, and the protected jobs workspace, redirecting the root and unknown paths to `/jobs`.

### `App` — React component · line 97

```
export default function App()
```

Renders the application inside a browser router and `AuthProvider`, with the configured routes.

# Dependencies

Project files this file uses:

- [frontend/src/components/ArtifactReview.jsx](/files/frontend/src/components/ArtifactReview.jsx.md)
- [frontend/src/components/BriefForm.jsx](/files/frontend/src/components/BriefForm.jsx.md)
- [frontend/src/components/FactReview.jsx](/files/frontend/src/components/FactReview.jsx.md)
- [frontend/src/components/ProtectedRoute.jsx](/files/frontend/src/components/ProtectedRoute.jsx.md)
- [frontend/src/components/SourceUpload.jsx](/files/frontend/src/components/SourceUpload.jsx.md)
- [frontend/src/components/StorylineReview.jsx](/files/frontend/src/components/StorylineReview.jsx.md)
- [frontend/src/context/AuthContext.jsx](/files/frontend/src/context/AuthContext.jsx.md)
- [frontend/src/pages/JobDetail.jsx](/files/frontend/src/pages/JobDetail.jsx.md)
- [frontend/src/pages/JobList.jsx](/files/frontend/src/pages/JobList.jsx.md)
- [frontend/src/pages/Login.jsx](/files/frontend/src/pages/Login.jsx.md)
- [frontend/src/pages/PasswordReset.jsx](/files/frontend/src/pages/PasswordReset.jsx.md)
- [frontend/src/pages/Signup.jsx](/files/frontend/src/pages/Signup.jsx.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
