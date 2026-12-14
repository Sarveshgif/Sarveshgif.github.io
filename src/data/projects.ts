/**
 * ALL PROJECT CONTENT LIVES HERE.
 *
 * Edit an entry, save, and the homepage, the /projects/ list and the
 * project's own page (/projects/<slug>/) all update.
 *
 * status:
 *   'placeholder'  – text still to be written by you (shows a "Placeholder" tag)
 *   'planned'      – not started yet (shows "Planned")
 *   'in-progress'  – being built (shows "In progress")
 *   'shipped'      – done (no tag)
 *
 * section:
 *   'selected' – shown as a card under "Selected work" on the homepage
 *   'building' – shown in the "Building now" list on the homepage
 *
 * Screenshots: put the image in public/projects/ and set
 *   image: { src: '/projects/my-shot.png', alt: 'What the image shows' }
 *
 * Metrics: only add numbers you measured yourself. Empty = nothing shown.
 *   metrics: [{ label: 'p99 latency', value: '120 ms', note: 'A100, batch 32' }]
 */

export type ProjectStatus = 'placeholder' | 'planned' | 'in-progress' | 'shipped';

export interface ProjectLink {
  label: string; // e.g. 'Code', 'Write-up', 'Demo', 'Paper'
  url: string;
}

export interface Metric {
  label: string;
  value: string;
  note?: string;
}

export interface Project {
  slug: string; // used in the URL: /projects/<slug>/
  title: string;
  summary: string; // one sentence, shown on cards
  status: ProjectStatus;
  section: 'selected' | 'building';
  tags: string[];
  period?: string; // e.g. 'Fall 2026'
  role?: string; // e.g. 'Solo project', 'Research assistant'
  problem?: string;
  approach?: string;
  deliverables?: string[]; // for planned work: what the project will produce
  metrics: Metric[];
  links: ProjectLink[];
  image?: { src: string; alt: string };
}

// Placeholder entries for now. Your real entries are in projects.drafts.ts.
export const projects: Project[] = [
  {
    slug: 'project-one',
    title: 'Project One',
    summary: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit.',
    status: 'placeholder',
    section: 'selected',
    tags: ['Lorem', 'Ipsum'],
    role: 'Lorem ipsum',
    period: 'Lorem ipsum',
    problem: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.',
    approach: 'Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore.',
    metrics: [],
    links: [],
  },
  {
    slug: 'project-two',
    title: 'Project Two',
    summary: 'Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.',
    status: 'placeholder',
    section: 'selected',
    tags: ['Lorem', 'Ipsum'],
    role: 'Lorem ipsum',
    period: 'Lorem ipsum',
    problem: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.',
    approach: 'Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore.',
    metrics: [],
    links: [],
  },
  {
    slug: 'project-three',
    title: 'Project Three',
    summary: 'Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris.',
    status: 'placeholder',
    section: 'selected',
    tags: ['Lorem', 'Ipsum'],
    role: 'Lorem ipsum',
    period: 'Lorem ipsum',
    problem: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.',
    approach: 'Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore.',
    metrics: [],
    links: [],
  },
  {
    slug: 'project-four',
    title: 'Project Four',
    summary: 'Duis aute irure dolor in reprehenderit in voluptate velit esse.',
    status: 'placeholder',
    section: 'selected',
    tags: ['Lorem', 'Ipsum'],
    role: 'Lorem ipsum',
    period: 'Lorem ipsum',
    problem: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.',
    approach: 'Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore.',
    metrics: [],
    links: [],
  },
];

export const statusLabel: Record<ProjectStatus, string | null> = {
  placeholder: 'Placeholder',
  planned: 'Planned',
  'in-progress': 'In progress',
  shipped: null,
};
