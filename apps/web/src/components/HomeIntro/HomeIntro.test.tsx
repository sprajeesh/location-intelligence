import { render, screen } from '@testing-library/react';
import { HomeIntro } from './HomeIntro';

jest.mock('next-intl', () => ({ useTranslations: () => (key: string) => key }));

describe('HomeIntro', () => {
  it('renders a heading, the description and a link to the FAQ', () => {
    render(<HomeIntro locale="en" />);
    expect(screen.getByRole('heading', { level: 2, name: 'title' })).toBeInTheDocument();
    expect(screen.getByText('body')).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'faqLink' })).toHaveAttribute('href', '/faq');
  });
});
