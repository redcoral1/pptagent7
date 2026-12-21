import { useState } from 'react';
import { api } from '../services/api';

const initialFormData = {
  topic: '',
  objective: '',
  audience: '',
  intended_use: '',
  slide_count: '',
  duration_minutes: '',
  tone: '',
  language: 'en',
  aspect_ratio: '16:9',
  output_format: 'pptx',
  constraints: '{}',
};

export default function BriefForm({ onCreated }) {
  const [formData, setFormData] = useState(initialFormData);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setSuccess('');

    const requiredFields = ['topic', 'objective', 'audience', 'intended_use'];
    if (requiredFields.some((field) => !formData[field].trim())) {
      setError('Complete the topic, objective, audience, and intended use before creating the brief.');
      return;
    }

    let constraints;
    try {
      constraints = JSON.parse(formData.constraints || '{}');
    } catch {
      setError('Constraints must be valid JSON.');
      return;
    }
    if (!constraints || Array.isArray(constraints) || typeof constraints !== 'object') {
      setError('Constraints must be a JSON object.');
      return;
    }

    const payload = {
      topic: formData.topic.trim(),
      objective: formData.objective.trim(),
      audience: formData.audience.trim(),
      intended_use: formData.intended_use.trim(),
      slide_count: formData.slide_count ? Number(formData.slide_count) : null,
      duration_minutes: formData.duration_minutes ? Number(formData.duration_minutes) : null,
      tone: formData.tone.trim() || null,
      language: formData.language.trim() || 'en',
      aspect_ratio: formData.aspect_ratio.trim() || '16:9',
      output_format: formData.output_format,
      constraints,
    };

    setSubmitting(true);
    try {
      const job = await api.createJob(payload);
      setSuccess(`Brief created${job?.id ? ` · ${job.id}` : ''}.`);
      if (typeof onCreated === 'function') onCreated(job);
      setFormData(initialFormData);
    } catch (requestError) {
      setError(requestError?.message || 'The brief could not be created. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <section className="brief-form-section" aria-labelledby="brief-form-title">
      <h2 id="brief-form-title">Presentation brief</h2>
      <p className="section-description">Set the audience and outcome before any presentation work begins.</p>
      <form className="brief-form" onSubmit={handleSubmit} noValidate data-testid="brief-form">
        <label className="field" htmlFor="brief-topic">Topic
          <input id="brief-topic" name="topic" value={formData.topic} onChange={handleChange} maxLength={500} data-testid="brief-topic" />
        </label>
        <label className="field" htmlFor="brief-objective">Objective
          <textarea id="brief-objective" name="objective" value={formData.objective} onChange={handleChange} maxLength={10000} rows={3} data-testid="brief-objective" />
        </label>
        <label className="field" htmlFor="brief-audience">Audience
          <textarea id="brief-audience" name="audience" value={formData.audience} onChange={handleChange} maxLength={5000} rows={2} data-testid="brief-audience" />
        </label>
        <label className="field" htmlFor="brief-intended-use">Intended use
          <textarea id="brief-intended-use" name="intended_use" value={formData.intended_use} onChange={handleChange} maxLength={5000} rows={2} data-testid="brief-intended-use" />
        </label>
        <div className="form-grid">
          <label className="field" htmlFor="brief-slide-count">Slide count (optional)
            <input id="brief-slide-count" name="slide_count" type="number" min="1" max="200" value={formData.slide_count} onChange={handleChange} data-testid="brief-slide-count" />
          </label>
          <label className="field" htmlFor="brief-duration">Duration in minutes (optional)
            <input id="brief-duration" name="duration_minutes" type="number" min="1" max="600" value={formData.duration_minutes} onChange={handleChange} data-testid="brief-duration" />
          </label>
          <label className="field" htmlFor="brief-tone">Tone (optional)
            <input id="brief-tone" name="tone" maxLength={100} value={formData.tone} onChange={handleChange} data-testid="brief-tone" />
          </label>
          <label className="field" htmlFor="brief-language">Language
            <input id="brief-language" name="language" maxLength={35} value={formData.language} onChange={handleChange} data-testid="brief-language" />
          </label>
          <label className="field" htmlFor="brief-aspect-ratio">Aspect ratio
            <input id="brief-aspect-ratio" name="aspect_ratio" maxLength={20} value={formData.aspect_ratio} onChange={handleChange} data-testid="brief-aspect-ratio" />
          </label>
          <label className="field" htmlFor="brief-output-format">Output format
            <select id="brief-output-format" name="output_format" value={formData.output_format} onChange={handleChange} data-testid="brief-output-format">
              <option value="pptx">PowerPoint (PPTX)</option>
              <option value="pptx_and_pdf">PowerPoint and PDF</option>
            </select>
          </label>
        </div>
        <label className="field" htmlFor="brief-constraints">Additional constraints (JSON object)
          <textarea id="brief-constraints" name="constraints" value={formData.constraints} onChange={handleChange} rows={3} data-testid="brief-constraints" />
        </label>
        {error && <p className="state-message state-error" role="alert" data-testid="brief-error">{error}</p>}
        {success && <p className="state-message state-success" role="status" data-testid="brief-created-message">{success}</p>}
        <button className="button button-primary" type="submit" disabled={submitting} data-testid="brief-create">
          {submitting ? 'Creating brief…' : 'Create brief'}
        </button>
      </form>
    </section>
  );
}
