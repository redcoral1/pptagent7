import { useCallback, useEffect, useState } from 'react';
import { getStoryline, updateStoryline } from '../services/api';

function readableEntry(value) {
  if (typeof value === 'string' || typeof value === 'number') {
    return String(value);
  }
  if (!value || typeof value !== 'object') {
    return 'Details unavailable';
  }
  return value.title || value.name || value.label || value.headline || 'Section details are available for review.';
}

function linesFrom(values) {
  if (!Array.isArray(values)) {
    return '';
  }
  return values
    .map((value) => (typeof value === 'string' ? value : readableEntry(value)))
    .join('\n');
}

export default function StorylineReview({ jobId }) {
  const [storyline, setStoryline] = useState(null);
  const [formData, setFormData] = useState({ thesis: '', evidence_gaps: '' });
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState('');
  const [saveError, setSaveError] = useState('');
  const [notice, setNotice] = useState('');
  const [saving, setSaving] = useState(false);

  const loadStoryline = useCallback(async () => {
    if (!jobId) {
      setLoadError('A presentation ID is required to load the storyline.');
      setLoading(false);
      return;
    }

    setLoading(true);
    setLoadError('');
    try {
      const result = await getStoryline(jobId);
      setStoryline(result || null);
      setFormData({
        thesis: result?.thesis || '',
        evidence_gaps: linesFrom(result?.evidence_gaps),
      });
    } catch (error) {
      setLoadError(error?.message || 'Unable to load the storyline.');
    } finally {
      setLoading(false);
    }
  }, [jobId]);

  useEffect(() => {
    loadStoryline();
  }, [loadStoryline]);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    setSaveError('');
    setNotice('');
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    const thesis = formData.thesis.trim();
    if (!storyline || !thesis) {
      setSaveError('A storyline thesis is required.');
      return;
    }

    setSaving(true);
    setSaveError('');
    setNotice('');
    try {
      const result = await updateStoryline(jobId, {
        thesis,
        sections: Array.isArray(storyline.sections) ? storyline.sections : [],
        evidence_gaps: formData.evidence_gaps
          .split('\n')
          .map((item) => item.trim())
          .filter(Boolean),
      });
      setStoryline(result || null);
      setFormData({
        thesis: result?.thesis || thesis,
        evidence_gaps: linesFrom(result?.evidence_gaps),
      });
      setNotice('Storyline changes saved.');
    } catch (error) {
      setSaveError(error?.message || 'Unable to save storyline changes.');
    } finally {
      setSaving(false);
    }
  };

  const slides = Array.isArray(storyline?.slide_specs) ? storyline.slide_specs : [];
  const sections = Array.isArray(storyline?.sections) ? storyline.sections : [];
  const evidenceGaps = Array.isArray(storyline?.evidence_gaps) ? storyline.evidence_gaps : [];

  return (
    <section
      className="storyline-review"
      aria-labelledby="storyline-review-title"
      data-testid="storyline-review"
    >
      <div className="section-heading">
        <div>
          <h2 id="storyline-review-title">Storyline and slide plan</h2>
          <p className="section-description">
            Review the thesis, evidence gaps, and ordered slide outline before approval.
          </p>
        </div>
        <button
          className="button button-secondary"
          type="button"
          onClick={loadStoryline}
          disabled={loading || saving}
          data-testid="storyline-refresh"
        >
          {loading ? 'Loading…' : 'Refresh'}
        </button>
      </div>

      {loading && (
        <p className="state-message" role="status" data-testid="storyline-loading">
          Loading storyline…
        </p>
      )}

      {!loading && loadError && (
        <div className="state-message state-error" role="alert" data-testid="storyline-load-error">
          <span>{loadError}</span>
          <button
            className="button button-secondary"
            type="button"
            onClick={loadStoryline}
            data-testid="storyline-retry"
          >
            Try again
          </button>
        </div>
      )}

      {!loading && !loadError && !storyline && (
        <p className="state-message" data-testid="storyline-empty">
          No storyline is available yet. The workflow has not supplied a reviewed outline.
        </p>
      )}

      {!loading && !loadError && storyline && (
        <>
          <div className="storyline-summary" data-testid="storyline-summary">
            <dl className="storyline-metadata">
              <div>
                <dt>Version</dt>
                <dd>{storyline.version_number ?? '—'}</dd>
              </div>
              <div>
                <dt>Status</dt>
                <dd>{storyline.status || 'Unavailable'}</dd>
              </div>
              <div>
                <dt>Approval</dt>
                <dd>{storyline.approved_at ? 'Approved' : 'Not approved'}</dd>
              </div>
            </dl>
          </div>

          <form
            className="storyline-edit-form"
            onSubmit={handleSubmit}
            noValidate
            data-testid="storyline-edit-form"
          >
            <div className="form-field">
              <label className="field-label" htmlFor="storyline-thesis">Central thesis</label>
              <textarea
                id="storyline-thesis"
                className="form-textarea"
                name="thesis"
                value={formData.thesis}
                onChange={handleChange}
                rows="3"
                maxLength="10000"
                required
                data-testid="storyline-thesis"
              />
            </div>
            <div className="form-field">
              <label className="field-label" htmlFor="storyline-evidence-gaps">Evidence gaps</label>
              <textarea
                id="storyline-evidence-gaps"
                className="form-textarea"
                name="evidence_gaps"
                value={formData.evidence_gaps}
                onChange={handleChange}
                rows="3"
                data-testid="storyline-evidence-gaps"
              />
              <p className="field-hint">
                Use one gap per line. Unverified extraction is not treated as confirmed evidence.
              </p>
            </div>
            {saveError && (
              <p className="state-message state-error" role="alert" data-testid="storyline-save-error">
                {saveError}
              </p>
            )}
            {notice && (
              <p className="state-message state-success" role="status" data-testid="storyline-save-success">
                {notice}
              </p>
            )}
            <div className="form-actions">
              <button
                className="button button-primary"
                type="submit"
                disabled={saving || !formData.thesis.trim()}
                data-testid="storyline-save"
              >
                {saving ? 'Saving…' : 'Save storyline'}
              </button>
            </div>
          </form>

          <section
            className="storyline-sections"
            aria-labelledby="storyline-sections-title"
            data-testid="storyline-sections"
          >
            <h3 id="storyline-sections-title">Sections</h3>
            {sections.length > 0 ? (
              <ol className="storyline-section-list">
                {sections.map((section, index) => (
                  <li key={`section-${index}`}>{readableEntry(section)}</li>
                ))}
              </ol>
            ) : (
              <p className="muted-text">No sections are recorded.</p>
            )}
          </section>

          <section
            className="evidence-gap-list"
            aria-labelledby="evidence-gaps-title"
            data-testid="evidence-gap-list"
          >
            <h3 id="evidence-gaps-title">Evidence gaps on record</h3>
            {evidenceGaps.length > 0 ? (
              <ul>
                {evidenceGaps.map((gap, index) => (
                  <li key={`gap-${index}`}>{readableEntry(gap)}</li>
                ))}
              </ul>
            ) : (
              <p className="muted-text">No evidence gaps are recorded.</p>
            )}
          </section>

          <section
            className="slide-outline"
            aria-labelledby="slide-outline-title"
            data-testid="slide-outline"
          >
            <div className="section-heading">
              <div>
                <h3 id="slide-outline-title">Ordered slide outline</h3>
                <p className="section-description">
                  Slide specifications are shown in their current order.
                </p>
              </div>
            </div>
            {slides.length > 0 ? (
              <ol className="slide-outline-list">
                {slides.map((slide, index) => (
                  <li
                    className="slide-outline-row"
                    key={slide.id || `slide-${index}`}
                    data-testid="slide-outline-row"
                  >
                    <div className="slide-position">{slide.position ?? index + 1}</div>
                    <div className="slide-outline-copy">
                      <h4>{slide.headline || 'Headline unavailable'}</h4>
                      <p>{slide.key_takeaway || 'Key message unavailable'}</p>
                      <p className="muted-text">
                        Purpose: {slide.purpose || 'Not specified'}
                      </p>
                    </div>
                    <span className="status-label">
                      {slide.locked ? 'Locked' : 'Unmodified'}
                    </span>
                  </li>
                ))}
              </ol>
            ) : (
              <p className="state-message" data-testid="slide-outline-empty">
                No slide specifications are available in this storyline.
              </p>
            )}
            <p className="field-hint" data-testid="slide-edit-limitation">
              The available update contract accepts thesis, sections, and evidence gaps only; slide add,
              remove, reorder, and edit actions are unavailable.
            </p>
          </section>
        </>
      )}
    </section>
  );
}
