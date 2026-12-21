import { describe, expect, it, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import BriefForm from './components/BriefForm';
import { api } from './services/api';

vi.mock('./services/api', () => ({
  api: {
    createJob: vi.fn(),
  },
}));

describe('brief creation journey', () => {
  it('submits the contract-shaped brief and presents the returned job identifier', async () => {
    const user = userEvent.setup();
    api.createJob.mockResolvedValue({
      id: 'job-8a1',
      topic: 'Market entry',
      status: 'brief_submitted',
      progress_percent: 0,
      clarification_items: [],
    });
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><BriefForm /></MemoryRouter>);

    expect(await screen.findByRole('heading', { name: 'Presentation brief' })).toBeTruthy();
    await user.type(await screen.findByLabelText('Topic'), 'Market entry');
    await user.type(await screen.findByLabelText('Objective'), 'Evaluate expansion options');
    await user.type(await screen.findByLabelText('Audience'), 'Regional leadership');
    await user.type(await screen.findByLabelText('Intended use'), 'Investment committee discussion');
    await user.click(await screen.findByRole('button', { name: 'Create brief' }));

    expect(await screen.findByRole('status')).toHaveTextContent('job-8a1');
    expect(api.createJob).toHaveBeenCalledWith(expect.objectContaining({
      topic: 'Market entry',
      objective: 'Evaluate expansion options',
      audience: 'Regional leadership',
      intended_use: 'Investment committee discussion',
      language: 'en',
      aspect_ratio: '16:9',
      output_format: 'pptx',
      constraints: {},
    }));
  });
});
