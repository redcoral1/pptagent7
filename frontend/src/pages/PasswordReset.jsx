import { useState } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../services/api';

export default function PasswordReset() {
  const [mode, setMode] = useState('request');
  const [formData, setFormData] = useState({ email: '', token: '', new_password: '' });
  const [error, setError] = useState('');
  const [message, setMessage] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
  };

  const handleModeChange = (nextMode) => {
    setMode(nextMode);
    setError('');
    setMessage('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setMessage('');
    setSubmitting(true);
    try {
      if (mode === 'request') {
        const response = await api.requestPasswordReset({ email: formData.email.trim() });
        setMessage(response?.message || 'If an account matches that address, reset instructions will be sent.');
        if (response?.delivery_available === false && response?.note) {
          setMessage(`${response.message} ${response.note}`);
        }
      } else {
        const response = await api.completePasswordReset({
          token: formData.token,
          new_password: formData.new_password,
        });
        setMessage(response?.message || 'Password reset completed.');
        setFormData((prev) => ({ ...prev, token: '', new_password: '' }));
      }
    } catch (requestError) {
      setError(requestError?.message || 'Your request could not be completed. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <main className="auth-page">
      <section className="auth-panel" aria-labelledby="password-reset-title">
        <p className="eyebrow">Account access</p>
        <h1 className="page-title" id="password-reset-title">Password reset</h1>
        <div className="text-tabs" role="tablist" aria-label="Password reset options">
          <button className="text-tab" type="button" role="tab" aria-selected={mode === 'request'} onClick={() => handleModeChange('request')} data-testid="reset-request-tab">Request a reset</button>
          <button className="text-tab" type="button" role="tab" aria-selected={mode === 'complete'} onClick={() => handleModeChange('complete')} data-testid="reset-complete-tab">Use a reset token</button>
        </div>
        <p className="section-description">Reset requests always receive the same account-independent response.</p>
        <form className="auth-form" onSubmit={handleSubmit} data-testid="password-reset-form">
          {mode === 'request' ? (
            <label className="field" htmlFor="reset-email">Email address
              <input id="reset-email" name="email" type="email" autoComplete="email" maxLength={320} required value={formData.email} onChange={handleChange} data-testid="reset-email" />
            </label>
          ) : (
            <>
              <label className="field" htmlFor="reset-token">Reset token
                <input id="reset-token" name="token" autoComplete="one-time-code" minLength={32} maxLength={512} required value={formData.token} onChange={handleChange} data-testid="reset-token" />
              </label>
              <label className="field" htmlFor="reset-new-password">New password
                <input id="reset-new-password" name="new_password" type="password" autoComplete="new-password" minLength={12} maxLength={128} required value={formData.new_password} onChange={handleChange} data-testid="reset-new-password" />
              </label>
            </>
          )}
          {error && <p className="state-message state-error" role="alert" data-testid="password-reset-error">{error}</p>}
          {message && <p className="state-message state-success" role="status" data-testid="password-reset-message">{message}</p>}
          <button className="button button-primary" type="submit" disabled={submitting} data-testid="password-reset-submit">
            {submitting ? 'Submitting…' : mode === 'request' ? 'Request reset' : 'Set new password'}
          </button>
        </form>
        <p className="auth-footer"><Link to="/login" data-testid="reset-login-link">Return to sign in</Link></p>
      </section>
    </main>
  );
}
