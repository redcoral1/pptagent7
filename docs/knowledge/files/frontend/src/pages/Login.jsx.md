---
type: Source File
title: frontend/src/pages/Login.jsx
description: Provides the sign-in screen, validates credentials, submits them to the login API, and returns the user to their previous route or the presentations page.
resource: frontend/src/pages/Login.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 123
symbols: 4
source_sha256: 7756d2a620a8e163f55ee87f9b13efa4b362944ac4a975ca58362f048c28b71b
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Provides the sign-in screen, validates credentials, submits them to the login API, and returns the user to their previous route or the presentations page.

# Functions and classes

### `validateLogin` — function · line 7

```
function validateLogin(formData)
```

Validates an email address and password from form data and returns an object containing any field-specific validation errors.

### `Login` — React component · line 19

```
export default function Login()
```

Renders the sign-in form and account links, submits valid credentials, and navigates to the requested or default page after successful login.

### `handleChange` — function · line 27

```
const handleChange = (e) =>
```

Updates the login form field named by the change event and clears that field’s validation error and any submission error.

### `handleSubmit` — function · line 40

```
const handleSubmit = async (event) =>
```

Prevents the form’s default submission, validates the credentials, calls the login API, and navigates on success or displays an error on failure.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
