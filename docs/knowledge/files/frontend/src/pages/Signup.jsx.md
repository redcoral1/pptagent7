---
type: Source File
title: frontend/src/pages/Signup.jsx
description: Provides account registration with email and password validation and displays account-creation results.
resource: frontend/src/pages/Signup.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 156
symbols: 4
source_sha256: d35c4ee3d67a3ffe4f3ba42817122d3e2e8fdb1b0d3d2e24e2d1eb9b4eb5a433
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Provides account registration with email and password validation and displays account-creation results.

# Functions and classes

### `validateSignup` — function · line 7

```
function validateSignup(formData)
```

Validates the email address and requires a password of 12 to 128 characters, returning an object containing any field-specific errors.

### `Signup` — React component · line 23

```
export default function Signup()
```

Renders the account-creation form, submits valid signup details, and displays success or error feedback with a link to sign in.

### `handleChange` — function · line 30

```
const handleChange = (e) =>
```

Updates the signup form field named by the change event, clears that field’s validation error and submission error, and clears any prior success result.

### `handleSubmit` — function · line 44

```
const handleSubmit = async (event) =>
```

Prevents the form’s default submission, validates the email and password, calls the signup API, and displays the created account or returned field and submission errors.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
