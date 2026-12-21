import { useCallback, useEffect, useState } from 'react';
import { approveJob, exportJob, getArtifacts } from '../services/api';

function displayDate(value) {
  if (!value) return '—';
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? '—' : date.toLocaleString();
}

function findingText(finding) {
  if (typeof finding === 'string') return finding;
  if (!finding || typeof finding !== 'object') return 'Finding details unavailable';
  return finding.message || finding.description || finding.title || 'Finding details unavailable';
}

export default function ArtifactReview({ jobId }) {
  const [artifacts, setArtifacts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState('');
  const [actionError, setActionError] = useState('');
  const [notice, setNotice] = useState('');
  const [acceptWarnings, setAcceptWarnings] = useState(false);
  const [notes, setNotes] = useState('');
  const [exportFormat, setExportFormat] = useState('pptx');
  const [busyAction, setBusyAction] = useState('');

  const loadArtifacts = useCallback(async () => {
    setLoading(true);
    setLoadError('');
    try {
      const response = await getArtifacts(jobId);
      setArtifacts(Array.isArray(response?.items) ? response.items : []);
    } catch (error) {
      setLoadError(error?.message || 'Unable to load artifact versions.');
    } finally {
      setLoading(false);
    }
  }, [jobId]);

  useEffect(() => {
    loadArtifacts();
  }, [loadArtifacts]);

  const latestArtifact = artifacts[0] || null;
  const latestIsApproved = Boolean(
    latestArtifact && String(latestArtifact.approval_status || '').startsWith('approved')
  );

  const handleApprove = async (event) => {
    event.preventDefault();
    if (!jobId || !latestArtifact) return;
    setBusyAction('approve');
    setActionError('');
    setNotice('');
    try {
      const result = await approveJob(jobId, {
        accept_warnings: acceptWarnings,
        notes: notes.trim() || null
      });
      setNotice(result?.message || 'Approval recorded.');
      await loadArtifacts();
    } catch (error) {
      setActionError(error?.message || 'Unable to record approval.');
    } finally {
      setBusyAction('');
    }
  };

  const handleExport = async (event) => {
    event.preventDefault();
    if (!jobId || !latestArtifact) return;
    setBusyAction('export');
    setActionError('');
    setNotice('');
    try {
      const result = await exportJob(jobId, { format: exportFormat });
      const links = [result?.pptx_url, result?.pdf_url].filter(Boolean);
      setNotice(result?.message || (links.length ? 'Export is ready.' : 'Export request completed.'));
      if (links.length) {
        setNotice(`${result?.message || 'Export is ready.'} ${links.join(' ')}`);
      }
    } catch (error) {
      setActionError(error?.message || 'Export is unavailable right now.');
    } finally {
      setBusyAction('');
    }
  };

  return (
    <section className="artifact-review" aria-labelledby="artifact-review-title" data-testid="artifact-review">
      <div className="section-heading">
        <div>
          <h2 id="artifact-review-title">Artifact review</h2>
          <p className="section-description">Review version history, quality findings, and approval status.</p>
        </div>
        <button
          className="button button-secondary"
          type="button"
          onClick={loadArtifacts}
          disabled={loading || busyAction !== ''}
          data-testid="artifact-refresh"
        >
          {loading ? 'Refreshing…' : 'Refresh'}
        </button>
      </div>

      {loading && <p className="state-message" role="status" data-testid="artifact-loading">Loading artifacts…</p>}

      {!loading && loadError && (
        <div className="state-message state-error" role="alert" data-testid="artifact-load-error">
          <span>{loadError}</span>
          <button className="button button-secondary" type="button" onClick={loadArtifacts} data-testid="artifact-retry">
            Try again
          </button>
        </div>
      )}

      {!loading && !loadError && artifacts.length === 0 && (
        <p className="state-message" data-testid="artifact-empty">No artifact versions are available yet.</p>
      )}

      {!loading && !loadError && artifacts.length > 0 && (
        <>
          <div className="artifact-list" data-testid="artifact-list">
            {artifacts.map((artifact) => (
              <article className="artifact-row" key={artifact.id} data-testid="artifact-row">
                <div className="artifact-row-heading">
                  <div>
                    <h3>Version {artifact.version_number ?? '—'}</h3>
                    <p className="muted-text">Created {displayDate(artifact.created_at)}</p>
                  </div>
                  <span className="status-label" data-testid="artifact-approval-status">
                    {artifact.approval_status || 'Status unavailable'}
                  </span>
                </div>

                <dl className="artifact-metadata">
                  <div>
                    <dt>PowerPoint</dt>
                    <dd>{artifact.pptx_storage_key ? 'Available' : 'Not available'}</dd>
                  </div>
                  <div>
                    <dt>PDF</dt>
                    <dd>{artifact.pdf_storage_key ? 'Available' : 'Not available'}</dd>
                  </div>
                  <div>
                    <dt>Change summary</dt>
                    <dd>{artifact.change_summary || 'No change summary provided'}</dd>
                  </div>
                </dl>

                {Array.isArray(artifact.qa_results) && artifact.qa_results.length > 0 ? (
                  <div className="qa-results" aria-label={`Quality results for version ${artifact.version_number ?? 'unknown'}`}>
                    <h4>Quality results</h4>
                    {artifact.qa_results.map((result) => (
                      <section className="qa-result" key={result.id} data-testid="artifact-qa-result">
                        <div className="qa-result-heading">
                          <strong>{result.status || 'Status unavailable'}</strong>
                          <span className="muted-text">{displayDate(result.created_at)}</span>
                        </div>
                        {result.summary && Object.keys(result.summary).length > 0 && (
                          <p className="qa-summary">
                            {typeof result.summary.message === 'string'
                              ? result.summary.message
                              : typeof result.summary.summary === 'string'
                                ? result.summary.summary
                                : 'Summary details are available for review.'}
                          </p>
                        )}
                        {Array.isArray(result.findings) && result.findings.length > 0 ? (
                          <ul className="qa-findings">
                            {result.findings.map((finding, index) => (
                              <li key={`${result.id}-finding-${index}`}>{findingText(finding)}</li>
                            ))}
                          </ul>
                        ) : (
                          <p className="muted-text">No findings recorded.</p>
                        )}
                      </section>
                    ))}
                  </div>
                ) : (
                  <p className="muted-text">No quality results are available for this version.</p>
                )}
              </article>
            ))}
          </div>

          {latestArtifact && !latestIsApproved && (
            <form className="artifact-action-panel" onSubmit={handleApprove} data-testid="artifact-approval-form">
              <h3>Approve latest version</h3>
              <p className="muted-text">Approval is recorded for the latest available artifact. Review its quality findings before proceeding.</p>
              <label className="checkbox-control" htmlFor="artifact-accept-warnings">
                <input
                  id="artifact-accept-warnings"
                  className="form-checkbox"
                  type="checkbox"
                  checked={acceptWarnings}
                  onChange={(event) => setAcceptWarnings(event.target.checked)}
                  data-testid="artifact-accept-warnings"
                />
                <span>I explicitly accept the reported warnings</span>
              </label>
              <label className="field-label" htmlFor="artifact-approval-notes">Approval notes</label>
              <textarea
                id="artifact-approval-notes"
                className="form-textarea"
                value={notes}
                onChange={(event) => setNotes(event.target.value)}
                rows="3"
                data-testid="artifact-approval-notes"
              />
              <button
                className="button button-primary"
                type="submit"
                disabled={busyAction !== ''}
                data-testid="artifact-approve"
              >
                {busyAction === 'approve' ? 'Recording approval…' : 'Approve latest version'}
              </button>
            </form>
          )}

          {latestArtifact && latestIsApproved && (
            <form className="artifact-action-panel" onSubmit={handleExport} data-testid="artifact-export-form">
              <h3>Export approved version</h3>
              <p className="muted-text">Exports remain unavailable until the presentation renderer is configured.</p>
              <label className="field-label" htmlFor="artifact-export-format">Format</label>
              <select
                id="artifact-export-format"
                className="form-select"
                value={exportFormat}
                onChange={(event) => setExportFormat(event.target.value)}
                data-testid="artifact-export-format"
              >
                <option value="pptx">PowerPoint (PPTX)</option>
                <option value="pdf">PDF</option>
                <option value="pptx_and_pdf">PowerPoint and PDF</option>
              </select>
              <button
                className="button button-primary"
                type="submit"
                disabled={busyAction !== ''}
                data-testid="artifact-export"
              >
                {busyAction === 'export' ? 'Requesting export…' : 'Request export'}
              </button>
            </form>
          )}
        </>
      )}

      {actionError && <p className="state-message state-error" role="alert" data-testid="artifact-action-error">{actionError}</p>}
      {notice && <p className="state-message state-success" role="status" data-testid="artifact-action-success">{notice}</p>}
    </section>
  );
}
