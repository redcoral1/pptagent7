import { useCallback, useEffect, useState } from 'react';
import { getFacts } from '../services/api';

function displayValue(value) {
  if (value === null || value === undefined || value === '') return '—';
  if (typeof value === 'string' || typeof value === 'number' || typeof value === 'boolean') {
    return String(value);
  }
  if (Array.isArray(value)) {
    return value.map((item) => displayValue(item)).join(', ');
  }
  if (typeof value === 'object') {
    const entries = Object.entries(value);
    if (entries.length === 0) return '—';
    return entries
      .map(([label, item]) => `${label.replaceAll('_', ' ')}: ${displayValue(item)}`)
      .join(' · ');
  }
  return '—';
}

function classificationLabel(value) {
  const labels = {
    source_fact: 'Source fact',
    derived_calculation: 'Derived calculation',
    assumption: 'Assumption',
    recommendation: 'Recommendation'
  };
  return labels[value] || value || 'Classification unavailable';
}

export default function FactReview({ jobId }) {
  const [facts, setFacts] = useState([]);
  const [reviewStatus, setReviewStatus] = useState('');
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState('');

  const loadFacts = useCallback(async () => {
    if (!jobId) {
      setFacts([]);
      setLoadError('A presentation ID is required to load extracted facts.');
      setLoading(false);
      return;
    }

    setLoading(true);
    setLoadError('');
    try {
      const response = await getFacts(jobId, reviewStatus || undefined);
      setFacts(Array.isArray(response?.items) ? response.items : []);
    } catch (error) {
      setLoadError(error?.message || 'Unable to load extracted facts.');
    } finally {
      setLoading(false);
    }
  }, [jobId, reviewStatus]);

  useEffect(() => {
    loadFacts();
  }, [loadFacts]);

  return (
    <section className="fact-review" aria-labelledby="fact-review-title" data-testid="fact-review">
      <div className="section-heading">
        <div>
          <h2 id="fact-review-title">Extracted facts</h2>
          <p className="section-description">Review values and their classification before relying on them in a storyline.</p>
        </div>
        <button
          className="button button-secondary"
          type="button"
          onClick={loadFacts}
          disabled={loading}
          data-testid="fact-refresh"
        >
          {loading ? 'Loading…' : 'Refresh'}
        </button>
      </div>

      <div className="fact-filter">
        <label className="field-label" htmlFor="fact-review-status">Review status</label>
        <select
          id="fact-review-status"
          className="form-select"
          value={reviewStatus}
          onChange={(event) => setReviewStatus(event.target.value)}
          data-testid="fact-review-status"
        >
          <option value="">All statuses</option>
          <option value="pending">Pending</option>
          <option value="reviewed">Reviewed</option>
          <option value="rejected">Rejected</option>
        </select>
      </div>

      {loading && <p className="state-message" role="status" data-testid="fact-loading">Loading extracted facts…</p>}

      {!loading && loadError && (
        <div className="state-message state-error" role="alert" data-testid="fact-load-error">
          <span>{loadError}</span>
          <button className="button button-secondary" type="button" onClick={loadFacts} data-testid="fact-retry">
            Try again
          </button>
        </div>
      )}

      {!loading && !loadError && facts.length === 0 && (
        <p className="state-message" data-testid="fact-empty">No extracted facts are available for this status.</p>
      )}

      {!loading && !loadError && facts.length > 0 && (
        <div className="fact-list" data-testid="fact-list">
          {facts.map((fact) => (
            <article className="fact-row" key={fact.id} data-testid="fact-row">
              <div className="fact-row-heading">
                <h3>{fact.label || 'Unlabelled fact'}</h3>
                <span className="status-label" data-testid="fact-review-label">
                  {fact.review_status || 'Review status unavailable'}
                </span>
              </div>
              <dl className="fact-metadata">
                <div>
                  <dt>Value</dt>
                  <dd data-testid="fact-value">{displayValue(fact.value)}{fact.unit ? ` ${fact.unit}` : ''}</dd>
                </div>
                <div>
                  <dt>Classification</dt>
                  <dd>{classificationLabel(fact.classification)}</dd>
                </div>
                <div>
                  <dt>Confidence</dt>
                  <dd>{fact.confidence == null || !Number.isFinite(Number(fact.confidence))
                    ? '—'
                    : `${Math.round(Number(fact.confidence) * 100)}%`}</dd>
                </div>
                <div>
                  <dt>Conflict group</dt>
                  <dd>{fact.conflict_group || 'None recorded'}</dd>
                </div>
              </dl>
              {fact.warning && <p className="state-message state-warning" data-testid="fact-warning">{fact.warning}</p>}
              <p className="field-hint">Source references are not included in the available facts response.</p>
            </article>
          ))}
        </div>
      )}
    </section>
  );
}
