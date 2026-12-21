---
type: Source File
title: frontend/src/pages/PasswordReset.jsx
description: Provides a screen to request password-reset instructions or submit a reset token and new password.
resource: frontend/src/pages/PasswordReset.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 89
symbols: 4
source_sha256: a79cc1467b5b94d4a702e8fb3c15b5aa6455058713c2d72c90d8adbfbb32229d
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Provides a screen to request password-reset instructions or submit a reset token and new password.

# Functions and classes

### `PasswordReset` — React component · line 5

```
export default function PasswordReset()
```

Renders request and token-based password-reset forms and shows submission status, success messages, or errors.

### `handleChange` — function · line 12

```
const handleChange = (e) =>
```

Updates the password-reset form field named by the change event.

### `handleModeChange` — function · line 20

```
const handleModeChange = (nextMode) =>
```

Switches between requesting a reset and using a reset token, and clears any displayed error or message.

### `handleSubmit` — function · line 26

```
const handleSubmit = async (e) =>
```

Submits the email to request reset instructions or submits the token and new password to complete a reset, then displays the response or an error.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
