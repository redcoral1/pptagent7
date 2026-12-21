import { describe, expect, it, vi } from 'vitest';
import { fireEvent, render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import BriefForm from './components/BriefForm';
import { api } from './services/api';

vi.mock('./services/api', () => ({
  api: {
    createJob: vi.fn(),
  },
}));

describe('presentation brief form', () => {
  it('shows the brief form and reports missing required context without submitting', async () => {
    const user = userEvent.setup();
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><BriefForm /></MemoryRouter>);

    expect(await screen.findByRole('heading', { name: 'Presentation brief' })).toBeTruthy();
    await user.click(await screen.findByRole('button', { name: 'Create brief' }));

    expect(await screen.findByRole('alert')).toHaveTextContent('Complete the topic, objective, audience, and intended use');
    expect(api.createJob).not.toHaveBeenCalled();
  });

  it('accepts a valid brief and displays the created job response', async () => {
    const user = userEvent.setup();
    api.createJob.mockResolvedValue({ id: 'job-42' });
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><BriefForm /></MemoryRouter>);

    await user.type(await screen.findByLabelText('Topic'), 'Annual strategy');
    await user.type(await screen.findByLabelText('Objective'), 'Align the leadership team');
    await user.type(await screen.findByLabelText('Audience'), 'Executive team');
    await user.type(await screen.findByLabelText('Intended use'), 'Quarterly planning');
    await user.click(await screen.findByRole('button', { name: 'Create brief' }));

    expect(await screen.findByRole('status')).toHaveTextContent('job-42');
    expect(api.createJob).toHaveBeenCalledWith(expect.objectContaining({
      topic: 'Annual strategy',
      objective: 'Align the leadership team',
      audience: 'Executive team',
      intended_use: 'Quarterly planning',
      constraints: {},
    }));
  });
});
