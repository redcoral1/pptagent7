import { useCallback, useEffect, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import ArtifactReview from '../components/ArtifactReview';
import FactReview from '../components/FactReview';
import SourceUpload from '../components/SourceUpload';
import StorylineReview from '../components/StorylineReview';
import { getJob, getTemplateProfile } from '../services/api';

function displayDate(value) {
  if (!value) {
    return '—';
  }
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? '—' : date.toLocaleString();
}

function warningText(warning) {
  if (typeof warning === 'string') {
    return warning;
  }
  if (!warning || typeof warning !== 'object') {
    return 'Warning details unavailable';
  }
  return warning.message || warning.description || warning.title || 'Warning details available for review.';
}

function TemplateProfile({ jobId }) {
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const loadProfile = useCallback(async () => {
    setLoading(true);
    setError('');
    try {
      const result = await getTemplateProfile(jobId);
      setProfile(result || null);
    } catch (loadFailure) {
      setProfile(null);
      setError(loadFailure?.message || 'Unable to load the template profile.');
    } finally {
      setLoading(false);
    }
  }, [jobId]);

  useEffect(() => {
    loadProfile();
  }, [loadProfile]);

  const warnings = Array.isArray(profile?.warnings) ? profile.warnings : [];

  return (
    <section
      className="template-profile"
      aria-labelledby="template-profile-title"
      data-testid="template-profile"
    >
      <div className="section-heading">
        <div>
          <h2 id="template-profile-title">Template profile</h2>
          <p className="section-description">
            Review template analysis and any reported design warnings.
          </p>
        </div>
        <button
          className="button button-secondary"
          type="button"
          onClick={loadProfile}
          disabled={loading}
          data-testid="template-profile-refresh"
        >
          {loading ? 'Loading…' : 'Refresh'}
        </button>
      </div>

      {loading && (
        <p className="state-message" role="status" data-testid="template-profile-loading">
          Loading template profile…
        </p>
      )}
      {!loading && error && (
        <div className="state-message state-error" role="alert" data-testid="template-profile-error">
          <span>{error}</span>
          <button
            className="button button-secondary"
            type="button"
            onClick={loadProfile}
            data-testid="template-profile-retry"
          >
            Try again
          </button>
        </div>
      )}
      {!loading && !error && profile && (
        <div className="template-profile-content" data-testid="template-profile-content">
          <dl className="template-metadata">
            <div>
              <dt>Analysis status</dt>
              <dd>{profile.analysis_status || 'Unavailable'}</dd>
            </div>
            <div>
              <dt>Profile confirmed</dt>
              <dd>{profile.confirmed_at ? displayDate(profile.confirmed_at) : 'Not confirmed'}</dd>
            </div>
            <div>
              <dt>Preview metadata</dt>
              <dd>
                {profile.preview_data && Object.keys(profile.preview_data).length > 0
                  ? 'Available'
                  : 'Not available'}
              </dd>
            </div>
          </dl>
          {warnings.length > 0 ? (
            <div className="template-warnings" data-testid="template-profile-warnings">
              <h3>Warnings</h3>
              <ul>
                {warnings.map((warning, index) => (
                  <li key={`template-warning-${index}`}>{warningText(warning)}</li>
                ))}
              </ul>
            </div>
          ) : (
            <p className="muted-text" data-testid="template-profile-no-warnings">
              No template warnings are recorded.
            </p>
          )}
        </div>
      )}
    </section>
  );
}

export default function JobDetail() {
  const { jobId } = useParams();
  const [job, setJob] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const loadJob = useCallback(async () => {
    if (!jobId) {
      setJob(null);
      setError('A presentation ID is required to open this workspace.');
      setLoading(false);
      return;
    }

    setLoading(true);
    setError('');
    try {
      const result = await getJob(jobId);
      setJob(result || null);
      if (!result) {
        setError('The presentation response did not include a job.');
      }
    } catch (loadFailure) {
      setJob(null);
      setError(loadFailure?.message || 'Unable to load this presentation.');
    } finally {
      setLoading(false);
    }
  }, [jobId]);

  useEffect(() => {
    loadJob();
  }, [loadJob]);

  if (loading) {
    return (
      <p className="state-message" role="status" data-testid="job-detail-loading">
        Loading presentation workspace…
      </p>
    );
  }

  if (error || !job) {
    return (
      <section className="page-content" data-testid="job-detail-error-state">
        <div className="state-message state-error" role="alert">
          <span>{error || 'Presentation details are unavailable.'}</span>
          <button
            className="button button-secondary"
            type="button"
            onClick={loadJob}
            data-testid="job-detail-retry"
          >
            Try again
          </button>
        </div>
        <Link className="text-link" to="/jobs" data-testid="job-detail-back-link">
          Back to presentations
        </Link>
      </section>
    );
  }

  const clarifications = Array.isArray(job.clarification_items) ? job.clarification_items : [];
  const reportedProgress = Number(job.progress_percent);
  const progress = Number.isFinite(reportedProgress)
    ? Math.min(100, Math.max(0, reportedProgress))
    : 0;

  return (
    <div className="page-content job-detail-page" data-testid="job-detail-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Presentation workspace</p>
          <h1 className="page-title">Presentation workspace</h1>
          <p className="page-subtitle">
            Track the brief, review source evidence, and inspect the current presentation plan.
          </p>
        </div>
        <button
          className="button button-secondary"
          type="button"
          onClick={loadJob}
          disabled={loading}
          data-testid="job-detail-refresh"
        >
          Refresh status
        </button>
      </header>

      <section className="job-overview" aria-labelledby="job-overview-title" data-testid="job-overview">
        <div className="section-heading">
          <div>
            <h2 id="job-overview-title">{job.topic || 'Untitled presentation'}</h2>
            <p className="section-description">
              Created {displayDate(job.created_at)} · Updated {displayDate(job.updated_at)}
            </p>
          </div>
          <span className="status-label" data-testid="job-status">
            {job.status || 'Status unavailable'}
          </span>
        </div>

        <div className="job-progress" data-testid="job-progress">
          <div className="job-progress-heading">
            <span>Workflow progress</span>
            <strong>{progress}%</strong>
          </div>
          <progress
            className="progress-indicator"
            value={progress}
            max="100"
            aria-label={`Workflow progress: ${progress}%`}
          />
          <p className="muted-text">
            Current checkpoint: {job.checkpoint || 'No checkpoint reported'}
          </p>
        </div>

        <dl className="job-metadata">
          <div><dt>Objective</dt><dd>{job.objective || 'Not provided'}</dd></div>
          <div><dt>Audience</dt><dd>{job.audience || 'Not provided'}</dd></div>
          <div><dt>Intended use</dt><dd>{job.intended_use || 'Not provided'}</dd></div>
          <div><dt>Slide count</dt><dd>{job.slide_count ?? 'Not specified'}</dd></div>
          <div>
            <dt>Duration</dt>
            <dd>{job.duration_minutes == null ? 'Not specified' : `${job.duration_minutes} minutes`}</dd>
          </div>
          <div><dt>Tone</dt><dd>{job.tone || 'Not specified'}</dd></div>
          <div><dt>Language</dt><dd>{job.language || '—'}</dd></div>
          <div><dt>Aspect ratio</dt><dd>{job.aspect_ratio || '—'}</dd></div>
          <div><dt>Output format</dt><dd>{job.output_format || '—'}</dd></div>
        </dl>

        {clarifications.length > 0 ? (
          <div className="clarification-request state-warning" data-testid="job-clarifications">
            <h3>Clarification needed</h3>
            <p>Review these questions before treating the brief as complete.</p>
            <ul>
              {clarifications.map((item, index) => (
                <li key={`job-clarification-${index}`}>
                  {item || 'Clarification details unavailable'}
                </li>
              ))}
            </ul>
          </div>
        ) : (
          <p className="muted-text" data-testid="job-no-clarifications">
            No clarification requests are currently reported.
          </p>
        )}
      </section>

      <SourceUpload jobId={jobId} />
      <TemplateProfile jobId={jobId} />
      <FactReview jobId={jobId} />
      <StorylineReview jobId={jobId} />
      <ArtifactReview jobId={jobId} />
    </div>
  );
}
