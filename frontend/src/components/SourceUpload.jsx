import { useState } from 'react';
import { api } from '../services/api';

export default function SourceUpload({ jobId, onUploaded }) {
  const [formData, setFormData] = useState({ file: null, purpose: 'source' });
  const [error, setError] = useState('');
  const [result, setResult] = useState(null);
  const [uploading, setUploading] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked, files } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : name === 'file' ? (files?.[0] || null) : value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setResult(null);
    if (!formData.file) {
      setError('Choose a source file to upload.');
      return;
    }
    if (!jobId) {
      setError('Create or select a presentation job before uploading a source.');
      return;
    }

    setUploading(true);
    try {
      const uploaded = await api.uploadSource(jobId, formData.file, formData.purpose);
      setResult(uploaded);
      if (typeof onUploaded === 'function') onUploaded(uploaded);
      setFormData((prev) => ({ ...prev, file: null }));
      const fileInput = document.getElementById('source-file');
      if (fileInput) fileInput.value = '';
    } catch (requestError) {
      setError(requestError?.message || 'The source could not be uploaded. Please try again.');
    } finally {
      setUploading(false);
    }
  };

  return (
    <section className="source-upload-section" aria-labelledby="source-upload-title">
      <h2 id="source-upload-title">Sources and template</h2>
      <p className="section-description">Attach reference material or a template. Extraction and scanning remain visibly pending until the service reports otherwise.</p>
      <form className="source-upload-form" onSubmit={handleSubmit} data-testid="source-upload-form">
        <label className="field" htmlFor="source-file">Choose a file
          <input id="source-file" name="file" type="file" accept=".docx,.pdf,.pptx,.xlsx,.txt,.jpg,.jpeg,.png,.gif" onChange={handleChange} data-testid="source-file" />
        </label>
        <label className="field" htmlFor="source-purpose">File purpose
          <select id="source-purpose" name="purpose" value={formData.purpose} onChange={handleChange} data-testid="source-purpose">
            <option value="source">Source material</option>
            <option value="template">Presentation template</option>
          </select>
        </label>
        {error && <p className="state-message state-error" role="alert" data-testid="source-upload-error">{error}</p>}
        <button className="button button-primary" type="submit" disabled={uploading || !jobId} data-testid="source-upload-submit">
          {uploading ? 'Uploading…' : 'Upload file'}
        </button>
      </form>
      {result && (
        <div className="source-result" role="status" data-testid="source-upload-result">
          <h3>{result.original_filename ?? 'Uploaded source'}</h3>
          <dl className="detail-list">
            <div><dt>Validation</dt><dd>{result.validation_status ?? '—'}</dd></div>
            <div><dt>Malware scan</dt><dd>{result.malware_scan_status ?? '—'}</dd></div>
            <div><dt>Extraction</dt><dd>{result.extraction_status ?? '—'}</dd></div>
            <div><dt>Size</dt><dd>{Number.isFinite(result.size_bytes) ? `${result.size_bytes.toLocaleString()} bytes` : '—'}</dd></div>
          </dl>
        </div>
      )}
    </section>
  );
}
