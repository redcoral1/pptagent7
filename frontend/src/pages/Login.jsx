import { useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { login } from '../services/api';

const initialFormData = { email: '', password: '' };

function validateLogin(formData) {
  const errors = {};
  const email = formData.email.trim();
  if (!email) errors.email = 'Enter your email address.';
  else if (email.length > 320 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    errors.email = 'Enter a valid email address.';
  }
  if (!formData.password) errors.password = 'Enter your password.';
  else if (formData.password.length > 128) errors.password = 'Password must be 128 characters or fewer.';
  return errors;
}

export default function Login() {
  const navigate = useNavigate();
  const location = useLocation();
  const [formData, setFormData] = useState(initialFormData);
  const [validationErrors, setValidationErrors] = useState({});
  const [submitError, setSubmitError] = useState('');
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
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    const errors = validateLogin(formData);
    setValidationErrors(errors);
    setSubmitError('');
    if (Object.keys(errors).length > 0) return;

    setSubmitting(true);
    try {
      await login({ email: formData.email.trim(), password: formData.password });
      const destination = location.state?.from?.pathname || '/jobs';
      navigate(destination, { replace: true });
    } catch (error) {
      setSubmitError(error?.message || 'Unable to sign in. Check your details and try again.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <section className="auth-page" data-testid="login-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Secure access</p>
          <h1 className="page-title">Login</h1>
          <p className="page-subtitle">Sign in to continue to your presentation workspace.</p>
        </div>
      </header>

      <form className="auth-form" onSubmit={handleSubmit} noValidate data-testid="login-form">
        <div className="form-field">
          <label className="field-label" htmlFor="login-email">Email address</label>
          <input
            id="login-email"
            className="form-input"
            type="email"
            name="email"
            value={formData.email}
            onChange={handleChange}
            autoComplete="email"
            maxLength="320"
            required
            aria-invalid={Boolean(validationErrors.email)}
            aria-describedby={validationErrors.email ? 'login-email-error' : undefined}
            data-testid="login-email"
          />
          {validationErrors.email && <span id="login-email-error" className="field-error" role="alert">{validationErrors.email}</span>}
        </div>

        <div className="form-field">
          <label className="field-label" htmlFor="login-password">Password</label>
          <input
            id="login-password"
            className="form-input"
            type="password"
            name="password"
            value={formData.password}
            onChange={handleChange}
            autoComplete="current-password"
            maxLength="128"
            required
            aria-invalid={Boolean(validationErrors.password)}
            aria-describedby={validationErrors.password ? 'login-password-error' : undefined}
            data-testid="login-password"
          />
          {validationErrors.password && <span id="login-password-error" className="field-error" role="alert">{validationErrors.password}</span>}
        </div>

        {submitError && <p className="state-message state-error" role="alert" data-testid="login-error">{submitError}</p>}

        <div className="form-actions">
          <button className="button button-primary" type="submit" disabled={submitting} data-testid="login-submit">
            {submitting ? 'Signing in…' : 'Sign in'}
          </button>
        </div>
        <nav className="auth-links" aria-label="Account options">
          <Link className="text-link" to="/password-reset" data-testid="login-reset-link">Forgot password?</Link>
          <Link className="text-link" to="/signup" data-testid="login-signup-link">Create an account</Link>
        </nav>
      </form>
    </section>
  );
}
