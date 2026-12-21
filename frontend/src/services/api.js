const API_BASE = '/api';

let accessToken = null;
let unauthorizedHandler = null;
let refreshInFlight = null;
const REFRESH_SESSION_HINT = 'has_refresh_session';

export function hasRefreshSession() {
  return localStorage.getItem(REFRESH_SESSION_HINT) === 'true';
}

function setRefreshSessionHint(hasSession) {
  if (hasSession) localStorage.setItem(REFRESH_SESSION_HINT, 'true');
  else localStorage.removeItem(REFRESH_SESSION_HINT);
}

export function setAccessToken(token) {
  accessToken = token || null;
}

export function getAccessToken() {
  return accessToken;
}

export function setUnauthorizedHandler(handler) {
  unauthorizedHandler = typeof handler === 'function' ? handler : null;
}

async function readResponse(response) {
  if (response.status === 204) return null;
  const text = await response.text();
  if (!text) return null;
  try {
    return JSON.parse(text);
  } catch {
    return { detail: text };
  }
}

function errorMessage(body, status) {
  if (body && typeof body.detail === 'string') return body.detail;
  if (body && typeof body.message === 'string') return body.message;
  return `Request failed (${status})`;
}

async function refreshAccessToken() {
  if (refreshInFlight) return refreshInFlight;
  refreshInFlight = (async () => {
    try {
      const response = await fetch(`${API_BASE}/auth/refresh`, {
        method: 'POST',
        credentials: 'include',
        headers: { Accept: 'application/json' }
      });
      const body = await readResponse(response);
      if (!response.ok || !body || !body.access_token) {
        setAccessToken(null);
        return false;
      }
      setAccessToken(body.access_token);
      return true;
    } catch {
      setAccessToken(null);
      return false;
    } finally {
      refreshInFlight = null;
    }
  })();
  return refreshInFlight;
}

async function request(path, options = {}) {
  const { auth = false, retryUnauthorized = true, ...fetchOptions } = options;
  const headers = new Headers(fetchOptions.headers || {});
  headers.set('Accept', 'application/json');
  if (auth && accessToken) headers.set('Authorization', `Bearer ${accessToken}`);
  if (fetchOptions.body && !(fetchOptions.body instanceof FormData) && !headers.has('Content-Type')) {
    headers.set('Content-Type', 'application/json');
  }

  let response;
  try {
    response = await fetch(`${API_BASE}${path}`, {
      ...fetchOptions,
      headers,
      credentials: 'include'
    });
  } catch {
    const error = new Error('Unable to reach the service. Check your connection and try again.');
    error.status = 0;
    throw error;
  }

  if (response.status === 401 && auth && retryUnauthorized) {
    const refreshed = await refreshAccessToken();
    if (refreshed) return request(path, { ...options, retryUnauthorized: false });
    setAccessToken(null);
    if (unauthorizedHandler) unauthorizedHandler();
  }

  const body = await readResponse(response);
  if (!response.ok) {
    const error = new Error(errorMessage(body, response.status));
    error.status = response.status;
    error.body = body;
    throw error;
  }
  return body;
}

function jsonBody(value) {
  return JSON.stringify(value);
}

export async function signup(payload) {
  return request('/auth/signup', { method: 'POST', body: jsonBody(payload) });
}

export async function login(payload) {
  const result = await request('/auth/login', { method: 'POST', body: jsonBody(payload) });
  setAccessToken(result && result.access_token);
  setRefreshSessionHint(true);
  return result;
}

export async function refreshSession() {
  if (!hasRefreshSession()) {
    setAccessToken(null);
    return null;
  }
  const refreshed = await refreshAccessToken();
  if (!refreshed) {
    setRefreshSessionHint(false);
    throw new Error('Your session could not be refreshed. Please sign in again.');
  }
  return { access_token: accessToken };
}

export async function logout() {
  try {
    return await request('/auth/logout', { method: 'POST' });
  } finally {
    setAccessToken(null);
    setRefreshSessionHint(false);
  }
}

export async function requestPasswordReset(payload) {
  return request('/auth/password-reset/request', { method: 'POST', body: jsonBody(payload) });
}

export async function completePasswordReset(payload) {
  return request('/auth/password-reset/complete', { method: 'POST', body: jsonBody(payload) });
}

export async function getHealth() {
  return request('/health', { method: 'GET' });
}

export async function listJobs({ status, limit = 20, offset = 0 } = {}) {
  const query = new URLSearchParams();
  if (status) query.set('status', status);
  query.set('limit', String(limit));
  query.set('offset', String(offset));
  return request(`/jobs?${query.toString()}`, { method: 'GET', auth: true });
}

export async function createJob(payload) {
  return request('/jobs', { method: 'POST', body: jsonBody(payload), auth: true });
}

export async function getJob(jobId) {
  return request(`/jobs/${encodeURIComponent(jobId)}`, { method: 'GET', auth: true });
}

export async function getFacts(jobId, reviewStatus) {
  const query = new URLSearchParams();
  if (reviewStatus) query.set('review_status', reviewStatus);
  const suffix = query.toString() ? `?${query.toString()}` : '';
  return request(`/jobs/${encodeURIComponent(jobId)}/facts${suffix}`, { method: 'GET', auth: true });
}

export async function getTemplateProfile(jobId) {
  return request(`/jobs/${encodeURIComponent(jobId)}/template-profile`, { method: 'GET', auth: true });
}

export async function getStoryline(jobId) {
  return request(`/jobs/${encodeURIComponent(jobId)}/storyline`, { method: 'GET', auth: true });
}

export async function updateStoryline(jobId, payload) {
  return request(`/jobs/${encodeURIComponent(jobId)}/storyline`, {
    method: 'PUT',
    body: jsonBody(payload),
    auth: true
  });
}

export async function approveJob(jobId, payload) {
  return request(`/jobs/${encodeURIComponent(jobId)}/approve`, {
    method: 'POST',
    body: jsonBody(payload),
    auth: true
  });
}

export async function getArtifacts(jobId) {
  return request(`/jobs/${encodeURIComponent(jobId)}/artifacts`, { method: 'GET', auth: true });
}

export async function exportJob(jobId, payload) {
  return request(`/jobs/${encodeURIComponent(jobId)}/export`, {
    method: 'POST',
    body: jsonBody(payload),
    auth: true
  });
}

export async function uploadSource(jobId, file, purpose = 'source') {
  const formData = new FormData();
  formData.append('file', file);
  formData.append('purpose', purpose);
  return request(`/jobs/${encodeURIComponent(jobId)}/sources`, {
    method: 'POST',
    body: formData,
    auth: true
  });
}

export const api = {
  createJob,
  uploadSource,
  requestPasswordReset,
  completePasswordReset
};
