import { useCallback, useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import BriefForm from '../components/BriefForm';
import { listJobs } from '../services/api';

const PAGE_SIZE = 20;

function displayDate(value) {
  if (!value) return '—';
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? '—' : date.toLocaleDateString();
}

export default function JobList() {
  const [jobs, setJobs] = useState([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [draftStatus, setDraftStatus] = useState('');
  const [statusFilter, setStatusFilter] = useState('');
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState('');

  const loadJobs = useCallback(async (requestedOffset = offset, requestedStatus = statusFilter) => {
    setLoading(true);
    setLoadError('');
    try {
      const response = await listJobs({
        status: requestedStatus || undefined,
        limit: PAGE_SIZE,
        offset: requestedOffset
      });
      setJobs(Array.isArray(response?.items) ? response.items : []);
      setTotal(Number.isFinite(Number(response?.total)) ? Number(response.total) : 0);
    } catch (error) {
      setJobs([]);
      setTotal(0);
      setLoadError(error?.message || 'Unable to load presentations. Try again.');
    } finally {
      setLoading(false);
    }
  }, [offset, statusFilter]);

  useEffect(() => {
    loadJobs();
  }, [loadJobs]);

  const handleApplyFilter = () => {
    const nextStatus = draftStatus.trim();
    setStatusFilter(nextStatus);
    setOffset(0);
    loadJobs(0, nextStatus);
  };

  const handlePreviousPage = () => {
    const nextOffset = Math.max(0, offset - PAGE_SIZE);
    setOffset(nextOffset);
    loadJobs(nextOffset);
  };

  const handleNextPage = () => {
    const nextOffset = offset + PAGE_SIZE;
    setOffset(nextOffset);
    loadJobs(nextOffset);
  };

  const handleCreated = async () => {
    setOffset(0);
    await loadJobs(0, statusFilter);
  };

  const pageStart = total === 0 ? 0 : offset + 1;
  const pageEnd = Math.min(offset + jobs.length, total);

  return (
    <div className="page-content job-list-page" data-testid="job-list-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Workspace</p>
          <h1 className="page-title">Presentations</h1>
          <p className="page-subtitle">Create a brief or continue reviewing a presentation in progress.</p>
        </div>
        <button
          className="button button-secondary"
          type="button"
          onClick={() => loadJobs()}
          disabled={loading}
          data-testid="job-list-refresh"
        >
          {loading ? 'Refreshing…' : 'Refresh list'}
        </button>
      </header>

      <BriefForm onCreated={handleCreated} />

      <section className="job-list-section" aria-labelledby="job-list-title" data-testid="job-list-section">
        <div className="section-heading">
          <div>
            <h2 id="job-list-title">Your presentations</h2>
            <p className="section-description">Status and workflow progress for presentations you own.</p>
          </div>
          <span className="muted-text" data-testid="job-list-total">{total} total</span>
        </div>

        <div className="job-list-filters">
          <label className="field-label" htmlFor="job-status-filter">Filter by status</label>
          <div className="filter-controls">
            <input
              id="job-status-filter"
              className="form-input"
              type="text"
              value={draftStatus}
              maxLength="40"
              onChange={(event) => setDraftStatus(event.target.value)}
              data-testid="job-status-filter"
            />
            <button
              className="button button-secondary"
              type="button"
              onClick={handleApplyFilter}
              disabled={loading}
              data-testid="job-status-apply"
            >
              Apply filter
            </button>
          </div>
        </div>

        {loading && <p className="state-message" role="status" data-testid="job-list-loading">Loading presentations…</p>}

        {!loading && loadError && (
          <div className="state-message state-error" role="alert" data-testid="job-list-error">
            <span>{loadError}</span>
            <button
              className="button button-secondary"
              type="button"
              onClick={() => loadJobs()}
              data-testid="job-list-retry"
            >
              Try again
            </button>
          </div>
        )}

        {!loading && !loadError && jobs.length === 0 && (
          <p className="state-message" data-testid="job-list-empty">
            {statusFilter ? 'No presentations match this status filter.' : 'No presentations yet. Create a brief to get started.'}
          </p>
        )}

        {!loading && !loadError && jobs.length > 0 && (
          <div className="table-scroll">
            <table className="data-table" data-testid="job-list-table">
              <thead>
                <tr>
                  <th scope="col">Presentation</th>
                  <th scope="col">Status</th>
                  <th scope="col">Progress</th>
                  <th scope="col">Checkpoint</th>
                  <th scope="col">Created</th>
                  <th scope="col"><span className="visually-hidden">Open</span></th>
                </tr>
              </thead>
              <tbody>
                {jobs.map((job) => {
                  const progress = Number.isFinite(Number(job?.progress_percent))
                    ? Math.min(100, Math.max(0, Number(job.progress_percent)))
                    : 0;
                  return (
                    <tr key={job.id} data-testid="job-row">
                      <th scope="row">{job.topic || 'Untitled presentation'}</th>
                      <td><span className="status-label">{job.status || 'Status unavailable'}</span></td>
                      <td>
                        <span className="job-list-progress-value">{progress}%</span>
                        <progress className="progress-indicator" value={progress} max="100" aria-label={`${job.topic || 'Presentation'} progress: ${progress}%`} />
                      </td>
                      <td>{job.checkpoint || 'No checkpoint reported'}</td>
                      <td>{displayDate(job.created_at)}</td>
                      <td>
                        <Link
                          className="text-link"
                          to={`/jobs/${encodeURIComponent(job.id)}`}
                          aria-label={`Open ${job.topic || 'presentation'}`}
                          data-testid="job-open-link"
                        >
                          Open
                        </Link>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        )}

        {!loading && !loadError && total > PAGE_SIZE && (
          <nav className="pagination" aria-label="Presentation pages" data-testid="job-list-pagination">
            <span className="muted-text">Showing {pageStart}–{pageEnd} of {total}</span>
            <div className="pagination-actions">
              <button
                className="button button-secondary"
                type="button"
                onClick={handlePreviousPage}
                disabled={offset === 0 || loading}
                data-testid="job-list-previous"
              >
                Previous
              </button>
              <button
                className="button button-secondary"
                type="button"
                onClick={handleNextPage}
                disabled={offset + PAGE_SIZE >= total || loading}
                data-testid="job-list-next"
              >
                Next
              </button>
            </div>
          </nav>
        )}
      </section>
    </div>
  );
}
