---
type: Source File
title: frontend/src/services/api.js
description: Provides frontend functions for authentication, session renewal, and requests to the backend health, job, review, artifact, export, and source-upload APIs.
resource: frontend/src/services/api.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 236
symbols: 28
source_sha256: faa0738139a58d24c2770dba32ad529947849a42e983a13b73a3504267f42e43
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:15Z'
status: stable
---

# Purpose

Provides frontend functions for authentication, session renewal, and requests to the backend health, job, review, artifact, export, and source-upload APIs.

# Functions and classes

### `hasRefreshSession` — function · line 8

```
export function hasRefreshSession()
```

Reads the `has_refresh_session` value from local storage and returns whether it is `true`.

### `setRefreshSessionHint` — function · line 12

```
function setRefreshSessionHint(hasSession)
```

Takes a boolean and stores or removes the `has_refresh_session` value in local storage; it returns nothing.

### `setAccessToken` — function · line 17

```
export function setAccessToken(token)
```

Takes an access token and stores it in memory, using `null` for a falsey value; it returns nothing.

### `getAccessToken` — function · line 21

```
export function getAccessToken()
```

Returns the access token currently stored in memory.

### `setUnauthorizedHandler` — function · line 25

```
export function setUnauthorizedHandler(handler)
```

Takes a handler and stores it if it is a function, otherwise clears the handler; it returns nothing.

### `readResponse` — function · line 29

```
async function readResponse(response)
```

Takes a fetch response and returns `null` for status 204 or an empty body, parsed JSON when possible, or an object containing the response text as `detail`.

### `errorMessage` — function · line 40

```
function errorMessage(body, status)
```

Takes a response body and status and returns its string `detail`, its string `message`, or a status-based fallback message.

### `refreshAccessToken` — function · line 46

```
async function refreshAccessToken()
```

Requests `POST /api/auth/refresh` with included credentials, stores a returned access token, and returns whether refresh succeeded.

### `request` — function · line 72

```
async function request(path, options = {})
```

Takes an API path and fetch options, sends a credentialed request with JSON and optional bearer-token headers, retries an authenticated 401 once after refreshing, and returns the parsed body or throws an error with status and body details.

### `jsonBody` — function · line 111

```
function jsonBody(value)
```

Takes a value and returns its JSON string representation.

### `signup` — function · line 115

```
export async function signup(payload)
```

Takes a signup payload and posts it to `/api/auth/signup`, returning the parsed response.

### `login` — function · line 119

```
export async function login(payload)
```

Takes a login payload, posts it to `/api/auth/login`, stores the returned access token and refresh-session hint, and returns the response.

### `refreshSession` — function · line 126

```
export async function refreshSession()
```

Uses the saved refresh-session hint to refresh the access token and returns it, or returns `null` when no refresh session is hinted; if refresh fails, it clears the hint and throws an error.

### `logout` — function · line 139

```
export async function logout()
```

Posts to `/api/auth/logout`, then clears the in-memory access token and refresh-session hint whether the request succeeds or fails.

### `requestPasswordReset` — function · line 148

```
export async function requestPasswordReset(payload)
```

Takes a password-reset request payload and posts it to `/api/auth/password-reset/request`, returning the parsed response.

### `completePasswordReset` — function · line 152

```
export async function completePasswordReset(payload)
```

Takes a password-reset completion payload and posts it to `/api/auth/password-reset/complete`, returning the parsed response.

### `getHealth` — function · line 156

```
export async function getHealth()
```

Requests `GET /api/health` and returns the parsed response.

### `listJobs` — function · line 160

```
export async function listJobs({ status, limit = 20, offset = 0 } = {})
```

Takes optional status, limit, and offset values, requests the matching authenticated jobs list from `/api/jobs`, and returns the parsed response.

### `createJob` — function · line 168

```
export async function createJob(payload)
```

Takes a job payload and posts it to authenticated `/api/jobs`, returning the parsed response.

### `getJob` — function · line 172

```
export async function getJob(jobId)
```

Takes a job ID and requests its authenticated details from `/api/jobs/{jobId}`, returning the parsed response.

### `getFacts` — function · line 176

```
export async function getFacts(jobId, reviewStatus)
```

Takes a job ID and optional review status, requests the matching authenticated facts from `/api/jobs/{jobId}/facts`, and returns the parsed response.

### `getTemplateProfile` — function · line 183

```
export async function getTemplateProfile(jobId)
```

Takes a job ID and requests its authenticated template profile from `/api/jobs/{jobId}/template-profile`, returning the parsed response.

### `getStoryline` — function · line 187

```
export async function getStoryline(jobId)
```

Takes a job ID and requests its authenticated storyline from `/api/jobs/{jobId}/storyline`, returning the parsed response.

### `updateStoryline` — function · line 191

```
export async function updateStoryline(jobId, payload)
```

Takes a job ID and storyline payload, sends an authenticated `PUT` to `/api/jobs/{jobId}/storyline`, and returns the parsed response.

### `approveJob` — function · line 199

```
export async function approveJob(jobId, payload)
```

Takes a job ID and approval payload, sends an authenticated `POST` to `/api/jobs/{jobId}/approve`, and returns the parsed response.

### `getArtifacts` — function · line 207

```
export async function getArtifacts(jobId)
```

Takes a job ID and requests its artifacts from the backend, returning the parsed response.

### `exportJob` — function · line 211

```
export async function exportJob(jobId, payload)
```

Takes a job ID and requests an export for that job, returning the parsed response.

### `uploadSource` — function · line 219

```
export async function uploadSource(jobId, file, purpose = 'source')
```

Takes a job ID and source file data and uploads the source for that job, returning the parsed response.

# Related

- [Architecture overview](/architecture.md)
