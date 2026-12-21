import { afterEach, describe, expect, it, vi } from 'vitest';
import { api, refreshSession } from './api';

afterEach(async () => {
  localStorage.clear();
});

describe('refreshSession', () => {
  it('does not request a refresh when no refresh session is recorded', async () => {
    const fetchSpy = vi.spyOn(globalThis, 'fetch');

    await expect(refreshSession()).resolves.toBeNull();
    expect(fetchSpy).not.toHaveBeenCalled();
  });
});

describe('API compatibility object', () => {
  it('exposes the operations used by the brief, source upload, and password reset flows', async () => {
    expect(api.createJob).toEqual(expect.any(Function));
    expect(api.uploadSource).toEqual(expect.any(Function));
    expect(api.requestPasswordReset).toEqual(expect.any(Function));
    expect(api.completePasswordReset).toEqual(expect.any(Function));
  });
});
