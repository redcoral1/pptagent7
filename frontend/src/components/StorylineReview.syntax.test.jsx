import { beforeEach, describe, expect, it, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import * as api from '../services/api';
import StorylineReview from './StorylineReview';

vi.mock('../services/api', () => ({
  getStoryline: vi.fn(),
  updateStoryline: vi.fn(),
}));

const storyline = {
  id: 'storyline-1',
  version_number: 2,
  thesis: 'A clear central message',
  sections: ['Context'],
  evidence_gaps: ['Confirm the source period'],
  status: 'draft',
  approved_at: null,
  slide_specs: [
    {
      id: 'slide-1',
      position: 1,
      purpose: 'Explain the context',
      headline: 'The market is changing',
      key_takeaway: 'The evidence supports a measured response',
      locked: false,
    },
  ],
};

describe('StorylineReview', () => {
  beforeEach(async () => {
    vi.clearAllMocks();
    api.getStoryline.mockResolvedValue(storyline);
    api.updateStoryline.mockResolvedValue({ ...storyline, thesis: 'Updated central message' });
  });

  it('renders the fetched slide outline and submits edited thesis and evidence gaps', async () => {
    const user = userEvent.setup();
    render(<StorylineReview jobId="job-1" />);

    expect(await screen.findByRole('heading', { name: 'Storyline and slide plan' })).toBeTruthy();
    expect(await screen.findByRole('heading', { name: 'The market is changing' })).toBeTruthy();
    expect(await screen.findByText('The evidence supports a measured response')).toBeTruthy();

    await user.clear(await screen.findByLabelText('Central thesis'));
    await user.type(await screen.findByLabelText('Central thesis'), 'Updated central message');
    await user.click(await screen.findByRole('button', { name: 'Save storyline' }));

    expect(await screen.findByRole('status')).toHaveTextContent('Storyline changes saved.');
    expect(api.updateStoryline).toHaveBeenCalledWith('job-1', {
      thesis: 'Updated central message',
      sections: ['Context'],
      evidence_gaps: ['Confirm the source period'],
    });
  });
});
