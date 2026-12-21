import { useState } from 'react';
import { Link } from 'react-router-dom';
import { signup } from '../services/api';

const initialFormData = { email: '', password: '' };

function validateSignup(formData) {
  const errors = {};
  const email = formData.email.trim();

  if (!email) errors.email = 'Enter your email address.';
  else if (email.length > 320 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    errors.email = 'Enter a valid email address.';
  }

  if (formData.password.length < 12 || formData.password.length > 128) {
    errors.password = 'Use a password between 12 and 128 characters.';
  }

  return errors;
}

export default function Signup() {
  const [formData, setFormData] = useState(initialFormData);
  const [validationErrors, setValidationErrors] = useState({});
  const [submitError, setSubmitError] = useState('');
  const [createdUser, setCreatedUser] = useState(null);
  const [submitting, setSubmitting] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
       ...prev,
       [name]: type === "checkbox" ? checked : value,
    }));
    setValidationErrors((prev) => {
      const { [name]: _omitted, ...rest } = prev;
      return rest;
    });
    setSubmitError('');
    setCreatedUser(null);
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setSubmitError('');
    setCreatedUser(null);

    const errors = validateSignup(formData);
    setValidationErrors(errors);
    if (Object.keys(errors).length > 0) return;

    setSubmitting(true);
    try {
      const user = await signup({
        email: formData.email.trim(),
        password: formData.password
      });
      setCreatedUser(user || null);
      setFormData((previousData) => ({ ...previousData, password: '' }));
    } catch (error) {
      const fieldErrors = error?.body?.field_errors;
      if (Array.isArray(fieldErrors) && fieldErrors.length > 0) {
        const nextErrors = {};
        fieldErrors.forEach((item) => {
          if (item?.field) nextErrors[item.field] = item.message || 'Check this field.';
        });
        setValidationErrors(nextErrors);
      }
      setSubmitError(error?.message || 'Unable to create your account. Try again.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <section className="auth-page signup-page" data-testid="signup-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Secure access</p>
          <h1 className="page-title">Signup</h1>
          <p className="page-subtitle">Create an account to manage your presentation workspace.</p>
        </div>
      </header>

      <form className="auth-form" onSubmit={handleSubmit} noValidate data-testid="signup-form">
        <div className="form-field">
          <label className="field-label" htmlFor="signup-email">Email address</label>
          <input
            id="signup-email"
            className="form-input"
            type="email"
            name="email"
            value={formData.email}
            onChange={handleChange}
            autoComplete="email"
            maxLength="320"
            required
            aria-invalid={Boolean(validationErrors.email)}
            aria-describedby={validationErrors.email ? 'signup-email-error' : undefined}
            data-testid="signup-email"
          />
          {validationErrors.email && (
            <span id="signup-email-error" className="field-error" role="alert">{validationErrors.email}</span>
          )}
        </div>

        <div className="form-field">
          <label className="field-label" htmlFor="signup-password">Password</label>
          <input
            id="signup-password"
            className="form-input"
            type="password"
            name="password"
            value={formData.password}
            onChange={handleChange}
            autoComplete="new-password"
            minLength="12"
            maxLength="128"
            required
            aria-invalid={Boolean(validationErrors.password)}
            aria-describedby={validationErrors.password ? 'signup-password-error' : 'signup-password-hint'}
            data-testid="signup-password"
          />
          {validationErrors.password ? (
            <span id="signup-password-error" className="field-error" role="alert">{validationErrors.password}</span>
          ) : (
            <p id="signup-password-hint" className="field-hint">Use 12 to 128 characters.</p>
          )}
        </div>

        {submitError && <p className="state-message state-error" role="alert" data-testid="signup-error">{submitError}</p>}

        {createdUser && (
          <div className="state-message state-success" role="status" data-testid="signup-success">
            <p>Account created for {createdUser.email || formData.email.trim()}.</p>
            <p className="muted-text">Sign in to continue to your presentation workspace.</p>
            <Link className="text-link" to="/login" data-testid="signup-login-link">Go to login</Link>
          </div>
        )}

        <div className="form-actions">
          <button className="button button-primary" type="submit" disabled={submitting} data-testid="signup-submit">
            {submitting ? 'Creating account…' : 'Create account'}
          </button>
        </div>

        <nav className="auth-links" aria-label="Account options">
          <span className="muted-text">Already have an account?</span>
          <Link className="text-link" to="/login" data-testid="signup-existing-login-link">Sign in</Link>
        </nav>
      </form>
    </section>
  );
}
