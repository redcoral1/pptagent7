---
type: Source File
title: frontend/src/services/http.js
description: Provides a shared fetch-based HTTP client that builds API URLs, serializes request bodies, parses responses, and reports readable errors.
resource: frontend/src/services/http.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 101
symbols: 5
source_sha256: e2375ca5cd03edbeabc9b26e35687495370858f2c3e96af2c6b500c60865c160
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Provides a shared fetch-based HTTP client that builds API URLs, serializes request bodies, parses responses, and reports readable errors.

# Functions and classes

### `toQuery` — function · line 9

```
function toQuery(params)
```

Takes an optional parameter object and returns a URL query string, omitting empty values and repeating keys for array values.

### `withBase` — function · line 21

```
function withBase(path)
```

Takes a path and returns it unchanged if it is absolute or already under `/api`, otherwise prefixes it with `/api`.

### `messageFrom` — function · line 29

```
function messageFrom(data, status)
```

Takes parsed response data and a status and returns a readable error message from its detail, message, or error fields, including formatted validation errors.

### `readBody` — function · line 46

```
async function readBody(response)
```

Takes a response and returns `null` for status 204 or an empty/unreadable body, parsed JSON when possible, or the response text when it is not JSON.

### `request` — function · line 67

```
export async function request(path, options = {})
```

Takes a path and optional method, params, body, headers, and signal, sends a fetch request under `/api`, and returns the parsed response or throws an error with status and response data.

# Related

- [Architecture overview](/architecture.md)
